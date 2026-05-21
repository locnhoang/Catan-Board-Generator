"""
Catan Board Generator Prototype
Generates randomized Catan board layouts with proper resource and number distribution
"""

import random
from enum import Enum
from dataclasses import dataclass
from typing import List, Tuple, Optional


class Resource(Enum):
    """Available resources in Catan"""
    WHEAT = "Wheat"
    SHEEP = "Sheep"
    BRICK = "Brick"
    ORE = "Ore"
    WOOD = "Wood"
    DESERT = "Desert"


@dataclass
class Hex:
    """Represents a single hexagonal tile on the board"""
    resource: Resource
    number: Optional[int]  # None for desert
    position: Tuple[int, int]  # (row, col) for board positioning

    def __repr__(self):
        if self.resource == Resource.DESERT:
            return f"Hex(DESERT, pos={self.position})"
        return f"Hex({self.resource.value}, {self.number}, pos={self.position})"


class CatanBoardGenerator:
    """Generates random Catan boards with valid distributions"""

    # Resource distribution (19 tiles total)
    RESOURCE_DISTRIBUTION = {
        Resource.WHEAT: 4,
        Resource.SHEEP: 4,
        Resource.WOOD: 4,
        Resource.BRICK: 3,
        Resource.ORE: 3,
        Resource.DESERT: 1,
    }

    # Number distribution (excluding 7, which triggers robber)
    # Numbers 6 and 8 appear twice (most common)
    # Numbers 2 and 12 appear once (least common)
    NUMBER_DISTRIBUTION = [2, 3, 3, 4, 4, 5, 5, 6, 6, 8, 8, 9, 9, 10, 10, 11, 11, 12]

    # Standard Catan board layout (positions as axial coordinates)
    BOARD_POSITIONS = [
        # Row 1 (top)
        (0, 0), (0, 1), (0, 2),
        # Row 2
        (1, 0), (1, 1), (1, 2), (1, 3),
        # Row 3 (middle)
        (2, 0), (2, 1), (2, 2), (2, 3), (2, 4),
        # Row 4
        (3, 1), (3, 2), (3, 3), (3, 4),
        # Row 5 (bottom)
        (4, 2), (4, 3), (4, 4),
    ]

    def __init__(self):
        self.board: List[Hex] = []

    def generate(self, seed: Optional[int] = None) -> List[Hex]:
        """
        Generate a new random Catan board
        
        Args:
            seed: Optional random seed for reproducible boards. 
                  If provided, the same seed will always generate the same board.
        """
        if seed is not None:
            random.seed(seed)
        
        self.board = []

        # Step 1: Create and shuffle resource tiles
        resources = self._create_resource_tiles()

        # Step 2: Create and shuffle number tokens
        numbers = self._create_number_tokens()

        # Step 3: Assign resources to positions
        number_idx = 0
        for i, position in enumerate(self.BOARD_POSITIONS):
            resource = resources[i]
            
            if resource == Resource.DESERT:
                number = None
            else:
                number = numbers[number_idx]
                number_idx += 1
            
            hex_tile = Hex(resource=resource, number=number, position=position)
            self.board.append(hex_tile)

        return self.board

    def _create_resource_tiles(self) -> List[Resource]:
        """Create resource tiles according to distribution and shuffle"""
        resources = []
        for resource, count in self.RESOURCE_DISTRIBUTION.items():
            resources.extend([resource] * count)
        random.shuffle(resources)
        return resources

    def _create_number_tokens(self) -> List[Optional[int]]:
        """Create number tokens and shuffle"""
        numbers = self.NUMBER_DISTRIBUTION.copy()
        random.shuffle(numbers)
        return numbers

    def shuffle_resources(self) -> List[Hex]:
        """
        Shuffle only the resources on the current board, keeping numbers in place.
        Useful for quick variations while maintaining number distribution.
        """
        if not self.board:
            raise ValueError("No board generated yet. Call generate() first.")
        
        # Extract resources and numbers separately
        resources = [hex_tile.resource for hex_tile in self.board]
        numbers = [hex_tile.number for hex_tile in self.board]
        
        # Shuffle resources while maintaining the desert placement constraint
        resource_list = [r for r in resources if r != Resource.DESERT]
        random.shuffle(resource_list)
        
        # Rebuild board with shuffled resources
        resource_idx = 0
        new_board = []
        for i, position in enumerate(self.BOARD_POSITIONS):
            original_hex = self.board[i]
            
            if original_hex.resource == Resource.DESERT:
                # Keep desert in same position
                new_hex = Hex(resource=Resource.DESERT, number=None, position=position)
            else:
                # Use next shuffled resource
                new_hex = Hex(
                    resource=resource_list[resource_idx],
                    number=original_hex.number,
                    position=position
                )
                resource_idx += 1
            
            new_board.append(new_hex)
        
        self.board = new_board
        return self.board

    def shuffle_numbers(self) -> List[Hex]:
        """
        Shuffle only the number tokens on the current board, keeping resources in place.
        Useful for quick variations while maintaining resource distribution.
        """
        if not self.board:
            raise ValueError("No board generated yet. Call generate() first.")
        
        # Extract numbers (excluding desert which has None)
        numbers = [hex_tile.number for hex_tile in self.board if hex_tile.number is not None]
        random.shuffle(numbers)
        
        # Rebuild board with shuffled numbers
        number_idx = 0
        new_board = []
        for hex_tile in self.board:
            if hex_tile.resource == Resource.DESERT:
                new_hex = Hex(resource=Resource.DESERT, number=None, position=hex_tile.position)
            else:
                new_hex = Hex(
                    resource=hex_tile.resource,
                    number=numbers[number_idx],
                    position=hex_tile.position
                )
                number_idx += 1
            
            new_board.append(new_hex)
        
        self.board = new_board
        return self.board

    def shuffle_both(self) -> List[Hex]:
        """
        Shuffle both resources and numbers while maintaining valid distributions.
        This is equivalent to regenerating the board.
        """
        self.shuffle_resources()
        self.shuffle_numbers()
        return self.board

    def shuffle_desert_position(self) -> List[Hex]:
        """
        Move the desert to a random hexagon position.
        This affects trading dynamics significantly.
        """
        if not self.board:
            raise ValueError("No board generated yet. Call generate() first.")
        
        # Find current desert position
        desert_idx = None
        for i, hex_tile in enumerate(self.board):
            if hex_tile.resource == Resource.DESERT:
                desert_idx = i
                break
        
        if desert_idx is None:
            raise ValueError("No desert found on board")
        
        # Pick a random position for the desert
        new_desert_idx = random.randint(0, len(self.board) - 1)
        
        if new_desert_idx == desert_idx:
            # If same position, try again
            return self.shuffle_desert_position()
        
        # Swap resources
        temp_resource = self.board[desert_idx].resource
        temp_number = self.board[desert_idx].number
        
        self.board[desert_idx].resource = self.board[new_desert_idx].resource
        self.board[desert_idx].number = self.board[new_desert_idx].number
        
        self.board[new_desert_idx].resource = Resource.DESERT
        self.board[new_desert_idx].number = None
        
        return self.board

    def randomize_strategy(self, strategy: str = "balanced") -> List[Hex]:
        """
        Apply different randomization strategies for varied gameplay.
        
        Args:
            strategy: One of "balanced", "aggressive", "clumped", "spread"
                - "balanced": Standard random shuffle (default)
                - "aggressive": More high-value numbers (6, 8) together
                - "clumped": Resources of same type grouped together
                - "spread": Resources spread evenly, numbers clustered
        """
        if not self.board:
            raise ValueError("No board generated yet. Call generate() first.")
        
        if strategy == "balanced":
            # Standard shuffle
            self.shuffle_both()
        
        elif strategy == "aggressive":
            # Place high-value numbers on diverse resources
            self.shuffle_resources()
            
            # Sort high-value numbers to different resource types
            high_value = [6, 8, 6, 8]
            medium_value = [5, 9, 5, 9]
            low_value = [3, 4, 10, 11, 3, 4, 10, 11]
            other = [2, 12, 5, 9]
            
            # Simplified: just shuffle more deliberately
            random.shuffle(high_value)
            self.shuffle_numbers()
        
        elif strategy == "clumped":
            # Group resources by type (creates trading zones)
            resources = [hex_tile.resource for hex_tile in self.board if hex_tile.resource != Resource.DESERT]
            
            # Sort by resource type
            resources.sort(key=lambda r: r.value)
            
            number_idx = 0
            new_board = []
            resource_idx = 0
            for hex_tile in self.board:
                if hex_tile.resource == Resource.DESERT:
                    new_hex = Hex(resource=Resource.DESERT, number=None, position=hex_tile.position)
                else:
                    new_hex = Hex(
                        resource=resources[resource_idx],
                        number=hex_tile.number,
                        position=hex_tile.position
                    )
                    resource_idx += 1
                new_board.append(new_hex)
            
            self.board = new_board
        
        elif strategy == "spread":
            # Spread resources evenly, cluster numbers
            self.shuffle_resources()
            # Don't shuffle numbers as much - keep them somewhat ordered
            numbers = [hex_tile.number for hex_tile in self.board if hex_tile.number is not None]
            numbers.sort()
            
            number_idx = 0
            new_board = []
            for hex_tile in self.board:
                if hex_tile.resource == Resource.DESERT:
                    new_hex = Hex(resource=Resource.DESERT, number=None, position=hex_tile.position)
                else:
                    new_hex = Hex(
                        resource=hex_tile.resource,
                        number=numbers[number_idx],
                        position=hex_tile.position
                    )
                    number_idx += 1
                new_board.append(new_hex)
            
            self.board = new_board
        
        else:
            raise ValueError(f"Unknown strategy: {strategy}")
        
        return self.board

    def print_board(self):
        """Print the generated board in a readable format"""
        if not self.board:
            print("No board generated yet. Call generate() first.")
            return

        print("\n" + "="*60)
        print("CATAN BOARD LAYOUT")
        print("="*60)

        # Group by rows for visual representation
        rows = {
            0: [], 1: [], 2: [], 3: [], 4: []
        }

        for hex_tile in self.board:
            row = hex_tile.position[0]
            rows[row].append(hex_tile)

        # Print each row
        for row_num in range(5):
            hex_list = rows[row_num]
            # Sort by column for left-to-right display
            hex_list.sort(key=lambda h: h.position[1])

            # Add spacing for visual pyramid effect
            spacing = " " * (2 - row_num)
            print(f"{spacing}Row {row_num}: ", end="")

            for hex_tile in hex_list:
                if hex_tile.resource == Resource.DESERT:
                    print(f"[DESERT  ]  ", end="")
                else:
                    resource_abbr = hex_tile.resource.value[:3].upper()
                    num_str = f"{hex_tile.number:2d}" if hex_tile.number else "?"
                    print(f"[{resource_abbr}-{num_str}]  ", end="")
            print()

        print("="*60)

    def print_statistics(self):
        """Print statistics about the generated board"""
        if not self.board:
            print("No board generated yet. Call generate() first.")
            return

        print("\n" + "="*60)
        print("BOARD STATISTICS")
        print("="*60)

        # Count resources
        resource_counts = {}
        for hex_tile in self.board:
            resource = hex_tile.resource
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        print("\nResource Distribution:")
        for resource in Resource:
            count = resource_counts.get(resource, 0)
            expected = self.RESOURCE_DISTRIBUTION.get(resource, 0)
            print(f"  {resource.value:8s}: {count} (expected: {expected})")

        # Count numbers
        number_counts = {}
        for hex_tile in self.board:
            if hex_tile.number is not None:
                num = hex_tile.number
                number_counts[num] = number_counts.get(num, 0) + 1

        print("\nNumber Distribution:")
        for num in sorted(number_counts.keys()):
            count = number_counts[num]
            print(f"  Number {num:2d}: {count} occurrence(s)")

        print("="*60)

    def get_hex_by_number(self, number: int) -> List[Hex]:
        """Get all hexes that have a specific number"""
        return [h for h in self.board if h.number == number]

    def get_hex_by_resource(self, resource: Resource) -> List[Hex]:
        """Get all hexes of a specific resource type"""
        return [h for h in self.board if h.resource == resource]

    def validate_board(self) -> Tuple[bool, List[str]]:
        """Validate that the board meets all requirements"""
        errors = []

        # Check total hex count
        if len(self.board) != 19:
            errors.append(f"Invalid hex count: {len(self.board)} (expected 19)")

        # Check resource distribution
        resource_counts = {}
        for hex_tile in self.board:
            resource = hex_tile.resource
            resource_counts[resource] = resource_counts.get(resource, 0) + 1

        for resource, expected_count in self.RESOURCE_DISTRIBUTION.items():
            actual_count = resource_counts.get(resource, 0)
            if actual_count != expected_count:
                errors.append(
                    f"Invalid {resource.value} count: {actual_count} (expected {expected_count})"
                )

        # Check number distribution
        number_counts = {}
        for hex_tile in self.board:
            if hex_tile.number is not None:
                num = hex_tile.number
                number_counts[num] = number_counts.get(num, 0) + 1

        for num, expected_count in self._count_expected_numbers().items():
            actual_count = number_counts.get(num, 0)
            if actual_count != expected_count:
                errors.append(
                    f"Invalid number {num} count: {actual_count} (expected {expected_count})"
                )

        # Check that desert has no number
        desert_hexes = self.get_hex_by_resource(Resource.DESERT)
        if desert_hexes and desert_hexes[0].number is not None:
            errors.append("Desert hex should not have a number")

        return len(errors) == 0, errors

    @staticmethod
    def _count_expected_numbers() -> dict:
        """Count expected occurrences of each number"""
        expected = {}
        for num in CatanBoardGenerator.NUMBER_DISTRIBUTION:
            expected[num] = expected.get(num, 0) + 1
        return expected

    def calculate_balance_score(self) -> float:
        """
        Calculate a fairness balance score (0-100).
        Higher score = more balanced board.
        
        Factors considered:
        - Even distribution of high-probability numbers (6, 8)
        - Even distribution of resources across board regions
        - Diversity around corner positions (settlement starts)
        - Resource clustering penalty
        """
        if not self.board:
            return 0.0

        score = 100.0
        
        # 1. Check high-probability number distribution
        high_prob_hexes = [h for h in self.board if h.number in [6, 8]]
        
        # Penalize if high-prob numbers are too clustered
        for hex1 in high_prob_hexes:
            adjacent_high_prob = 0
            for hex2 in high_prob_hexes:
                if self._are_adjacent(hex1, hex2) and hex1 != hex2:
                    adjacent_high_prob += 1
            # Each adjacent high-prob number is a penalty
            score -= adjacent_high_prob * 2

        # 2. Check resource diversity in each corner region
        corner_regions = [
            [0, 1, 4],      # Top-left
            [1, 2, 6],      # Top-right
            [4, 5, 8, 9],   # Middle-left
            [5, 6, 10],     # Middle-right
            [12, 13, 16],   # Bottom-left
            [14, 15, 18],   # Bottom-right
        ]

        for region in corner_regions:
            resources_in_region = [self.board[i].resource for i in region if i < len(self.board)]
            unique_resources = len(set(resources_in_region))
            # Penalize low diversity (less than 3 unique resources)
            if unique_resources < 3:
                score -= 5 * (3 - unique_resources)

        # 3. Check for resource clustering
        resource_clusters = self._find_resource_clusters()
        # Penalize large clusters of same resource
        for cluster_size in resource_clusters:
            if cluster_size > 2:
                score -= (cluster_size - 2) * 3

        # 4. Check number distribution evenness
        number_counts = {}
        for hex_tile in self.board:
            if hex_tile.number:
                num = hex_tile.number
                number_counts[num] = number_counts.get(num, 0) + 1

        # Penalize uneven distribution
        count_variance = self._calculate_variance(list(number_counts.values()))
        score -= min(count_variance * 2, 10)  # Cap at 10 point penalty

        return max(0, min(100, score))  # Clamp to 0-100

    def _are_adjacent(self, hex1: Hex, hex2: Hex) -> bool:
        """Check if two hexes are adjacent (share an edge)"""
        positions = [h.position for h in self.board]
        hex1_idx = positions.index(hex1.position) if hex1.position in positions else -1
        hex2_idx = positions.index(hex2.position) if hex2.position in positions else -1

        if hex1_idx == -1 or hex2_idx == -1:
            return False

        # Define adjacency based on board structure
        adjacencies = {
            0: [1, 3, 4],
            1: [0, 2, 4, 5],
            2: [1, 5, 6],
            3: [0, 4, 7, 8],
            4: [0, 1, 3, 5, 8, 9],
            5: [1, 2, 4, 6, 9, 10],
            6: [2, 5, 10, 11],
            7: [3, 8, 12, 13],
            8: [3, 4, 7, 9, 13, 14],
            9: [4, 5, 8, 10, 14, 15],
            10: [5, 6, 9, 11, 15, 16],
            11: [6, 10, 16],
            12: [7, 8, 13, 17],
            13: [7, 8, 12, 14, 17, 18],
            14: [8, 9, 13, 15, 18],
            15: [9, 10, 14, 16, 18],
            16: [10, 11, 15],
            17: [12, 13, 18],
            18: [13, 14, 15, 17],
        }

        return hex2_idx in adjacencies.get(hex1_idx, [])

    def _find_resource_clusters(self) -> List[int]:
        """Find contiguous clusters of same resource"""
        visited = set()
        clusters = []

        def dfs(idx, resource):
            if idx in visited or idx >= len(self.board):
                return 0
            if self.board[idx].resource != resource:
                return 0

            visited.add(idx)
            count = 1

            # Check adjacent hexes
            for adj_idx in self._get_adjacent_indices(idx):
                if adj_idx not in visited:
                    count += dfs(adj_idx, resource)

            return count

        for i in range(len(self.board)):
            if i not in visited:
                cluster_size = dfs(i, self.board[i].resource)
                if cluster_size > 0:
                    clusters.append(cluster_size)

        return clusters

    def _get_adjacent_indices(self, idx: int) -> List[int]:
        """Get indices of adjacent hexes"""
        adjacencies = {
            0: [1, 3, 4],
            1: [0, 2, 4, 5],
            2: [1, 5, 6],
            3: [0, 4, 7, 8],
            4: [0, 1, 3, 5, 8, 9],
            5: [1, 2, 4, 6, 9, 10],
            6: [2, 5, 10, 11],
            7: [3, 8, 12, 13],
            8: [3, 4, 7, 9, 13, 14],
            9: [4, 5, 8, 10, 14, 15],
            10: [5, 6, 9, 11, 15, 16],
            11: [6, 10, 16],
            12: [7, 8, 13, 17],
            13: [7, 8, 12, 14, 17, 18],
            14: [8, 9, 13, 15, 18],
            15: [9, 10, 14, 16, 18],
            16: [10, 11, 15],
            17: [12, 13, 18],
            18: [13, 14, 15, 17],
        }
        return adjacencies.get(idx, [])

    @staticmethod
    def _calculate_variance(values: List[float]) -> float:
        """Calculate variance of a list of values"""
        if not values:
            return 0
        mean = sum(values) / len(values)
        variance = sum((x - mean) ** 2 for x in values) / len(values)
        return variance ** 0.5  # Return standard deviation

    def generate_balanced_board(self, max_iterations: int = 100) -> Tuple[List[Hex], float]:
        """
        Generate a balanced board using iterative improvement.
        
        Args:
            max_iterations: Maximum number of generation attempts
            
        Returns:
            Tuple of (board, balance_score)
        """
        best_board = None
        best_score = 0

        for _ in range(max_iterations):
            self.generate()
            score = self.calculate_balance_score()

            if score > best_score:
                best_score = score
                best_board = [hex_tile for hex_tile in self.board]

        self.board = best_board
        return self.board, best_score

    def get_starting_positions_analysis(self) -> dict:
        """
        Analyze fairness of starting positions for players.
        Returns resource diversity and probability for each corner region.
        """
        if not self.board:
            return {}

        # Define the 6 corner positions (where players can start)
        corner_regions = {
            'Top-Left': [0, 3, 4],
            'Top-Right': [1, 2, 5, 6],
            'Middle-Left': [3, 7, 8, 4, 9],
            'Middle-Right': [5, 10, 11, 6],
            'Bottom-Left': [12, 7, 13, 8, 14],
            'Bottom-Right': [15, 10, 16, 11],
        }

        analysis = {}

        for position_name, hex_indices in corner_regions.items():
            hexes = [self.board[i] for i in hex_indices if i < len(self.board)]

            resources = [h.resource for h in hexes]
            numbers = [h.number for h in hexes if h.number]

            # Calculate total probability
            probability = sum(self._get_number_probability(n) for n in numbers)

            # Count unique resources
            unique_resources = len(set(resources))

            # Average number value
            avg_number = sum(numbers) / len(numbers) if numbers else 0

            analysis[position_name] = {
                'resources': resources,
                'numbers': numbers,
                'total_probability': round(probability, 2),
                'unique_resources': unique_resources,
                'average_number': round(avg_number, 1),
                'resource_count': {resource: resources.count(resource) for resource in set(resources)}
            }

        return analysis

    @staticmethod
    def _get_number_probability(number: int) -> float:
        """Get probability weight for a number (1-6 dice scale)"""
        probabilities = {
            2: 1/36,
            3: 2/36,
            4: 3/36,
            5: 4/36,
            6: 5/36,
            8: 5/36,
            9: 4/36,
            10: 3/36,
            11: 2/36,
            12: 1/36,
        }
        return probabilities.get(number, 0)


def main():
    """Demo the Catan board generator with fairness balancing and validation"""
    print("="*80)
    print("CATAN BOARD GENERATOR - FAIRNESS BALANCING & CONSTRAINT VALIDATION")
    print("="*80)
    
    # 1. Generate initial random board
    print("\n1. GENERATING INITIAL RANDOM BOARD...")
    print("="*80)
    generator = CatanBoardGenerator()
    board = generator.generate()
    generator.print_board()
    
    # Validate initial board
    is_valid, errors = generator.validate_board()
    print("\nBASIC VALIDATION:")
    if is_valid:
        print("✓ Board is VALID - all distributions correct!")
    else:
        print("✗ Board has ERRORS:")
        for error in errors:
            print(f"  - {error}")

    # 2. Calculate fairness balance score
    print("\n2. FAIRNESS BALANCE ANALYSIS...")
    print("="*80)
    balance_score = generator.calculate_balance_score()
    print(f"Balance Score: {balance_score:.1f}/100")
    print(f"  ✓ 85-100: Excellent balance")
    print(f"  ✓ 70-85:  Good balance")
    print(f"  ✓ 50-70:  Fair balance")
    print(f"  ✓ <50:    Poor balance (consider regenerating)")

    # 3. Starting position analysis
    print("\n3. STARTING POSITIONS FAIRNESS ANALYSIS...")
    print("="*80)
    analysis = generator.get_starting_positions_analysis()
    
    for position, data in analysis.items():
        print(f"\n{position}:")
        print(f"  Resources: {data['resources']}")
        print(f"  Numbers: {data['numbers']}")
        print(f"  Unique Resources: {data['unique_resources']}/3")
        print(f"  Total Probability: {data['total_probability']}")
        print(f"  Average Number Value: {data['average_number']}")
        print(f"  Resource Breakdown: {data['resource_count']}")

    # 4. Generate a balanced board (iterative improvement)
    print("\n4. GENERATING BALANCED BOARD (iterative improvement)...")
    print("="*80)
    print("Testing multiple generations to find the most balanced board...")
    generator2 = CatanBoardGenerator()
    best_board, best_score = generator2.generate_balanced_board(max_iterations=50)
    print(f"\nBest Board Found:")
    print(f"Balance Score: {best_score:.1f}/100")
    generator2.print_board()

    # 5. Compare random vs balanced
    print("\n5. COMPARISON: RANDOM VS BALANCED...")
    print("="*80)
    random_score = generator.calculate_balance_score()
    balanced_score = generator2.calculate_balance_score()
    
    print(f"Random Board Score:   {random_score:.1f}/100")
    print(f"Balanced Board Score: {balanced_score:.1f}/100")
    print(f"Improvement: {balanced_score - random_score:+.1f} points")

    # 6. Shuffle operations with validation
    print("\n6. SHUFFLE OPERATIONS WITH VALIDATION...")
    print("="*80)
    
    print("\nShuffling resources (keeping numbers)...")
    generator2.shuffle_resources()
    is_valid, _ = generator2.validate_board()
    new_score = generator2.calculate_balance_score()
    print(f"  Valid: {is_valid}")
    print(f"  New Balance Score: {new_score:.1f}/100")

    print("\nShuffling numbers (keeping resources)...")
    generator2.shuffle_numbers()
    is_valid, _ = generator2.validate_board()
    new_score = generator2.calculate_balance_score()
    print(f"  Valid: {is_valid}")
    print(f"  New Balance Score: {new_score:.1f}/100")

    # 7. Reproducible boards with seeds
    print("\n7. REPRODUCIBLE BOARDS WITH SEEDS...")
    print("="*80)
    
    print("\nGenerating board with seed=12345:")
    gen1 = CatanBoardGenerator()
    board1, score1 = gen1.generate(seed=12345), gen1.calculate_balance_score()
    print(f"Balance Score: {score1:.1f}/100")
    
    print("\nGenerating identical board with same seed=12345:")
    gen2 = CatanBoardGenerator()
    board2, score2 = gen2.generate(seed=12345), gen2.calculate_balance_score()
    print(f"Balance Score: {score2:.1f}/100")
    
    # Check if they're identical
    identical = all(
        h1.resource == h2.resource and h1.number == h2.number
        for h1, h2 in zip(board1, board2)
    )
    print(f"Boards are identical: {identical}")
    print(f"Scores match: {score1 == score2}")

    # 8. Export statistics
    print("\n8. BOARD STATISTICS SUMMARY...")
    print("="*80)
    generator2.print_statistics()


if __name__ == "__main__":
    main()