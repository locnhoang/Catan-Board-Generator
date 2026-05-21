# Catan Board Generator - Complete Package

A professional, production-quality Catan board generator with fairness balancing, constraint validation, and stunning visual rendering.

## 📁 Folder Structure

```
catan-board-generator/
├── catan_board_ultimate.html       # Main visual board (use this!)
├── catan_board_generator.py        # Python backend for fairness/validation
├── CATAN_GENERATOR_GUIDE.md        # Complete documentation
├── README.md                       # This file
└── images/                         # Official hexagon textures
    ├── wood.jpg                    # Forest hexagon
    ├── wheat.jpg                   # Wheat field hexagon
    ├── sheep.jpg                   # Pasture hexagon
    ├── brick.jpg                   # Hills/brick hexagon
    ├── ore.jpg                     # Mountain/ore hexagon
    └── desert.jpg                  # Desert hexagon
```

## 🚀 Quick Start

### Option 1: Interactive Web Board (Recommended)
1. Open `catan_board_ultimate.html` in any modern web browser
2. Click "New Board" to generate a random Catan board
3. Use the control panel to shuffle, move desert, or generate balanced boards
4. Images in the `images/` folder will automatically load

**No server required!** Just open the HTML file directly.

### Option 2: Python Backend (Advanced)
For programmatic board generation with full fairness analysis:

```bash
python catan_board_generator.py
```

This will:
- Generate a random board with full statistics
- Analyze starting position fairness
- Generate an optimized balanced board (iterative improvement)
- Display comprehensive validation and balance scores

## 🎮 Features

### Visual Board (`catan_board_ultimate.html`)
- ✅ **Official Hexagon Textures** - Uses your authentic game board images
- ✅ **Dynamic Generation** - Generate new boards instantly
- ✅ **Shuffle Operations** - Shuffle resources, numbers, or both
- ✅ **Balance Scoring** - Real-time fairness metrics
- ✅ **Desert Movement** - Dynamically move the robber
- ✅ **Statistics** - Real-time resource and number distribution
- ✅ **Trading Ports** - All 8 ports displayed around the board
- ✅ **Responsive Design** - Works on desktop and tablet

### Python Backend (`catan_board_generator.py`)
- ✅ **Fairness Balancing** - Calculate balance scores (0-100)
- ✅ **Constraint Validation** - Verify all Catan rules
- ✅ **Starting Position Analysis** - Evaluate corner region fairness
- ✅ **Iterative Improvement** - Find most balanced board from multiple generations
- ✅ **Reproducible Boards** - Use seeds for consistent generation
- ✅ **Advanced Queries** - Find hexes by number or resource

## 🎨 Image Reference

The `images/` folder contains official Catan hexagon textures:

| File | Resource | Description |
|------|----------|-------------|
| `wood.jpg` | Wood/Forest | Dense green forest with trees |
| `wheat.jpg` | Wheat/Fields | Golden wheat with harvest detail |
| `sheep.jpg` | Sheep/Pasture | Lush green pasture with livestock |
| `brick.jpg` | Brick/Hills | Rustic hillside terrain |
| `ore.jpg` | Ore/Mountains | Purple mountains with peaks |
| `desert.jpg` | Desert | Sandy desert landscape |

## 📊 How It Works

### Board Generation
1. Randomly shuffles 19 resource tiles (4-4-4-3-3-1 distribution)
2. Randomly assigns 18 number tokens (2-12, excluding 7)
3. Ensures desert has no number token
4. Validates all constraints automatically

### Fairness Balancing
- Analyzes high-probability number (6, 8) distribution
- Checks for resource clustering
- Evaluates starting position diversity
- Generates multiple boards and returns the most balanced
- Scores from 0-100 (85+ is excellent)

### Constraint Validation
✅ 19 total hexagons  
✅ Correct resource counts (4-4-4-3-3-1)  
✅ Correct number distribution (6 & 8 twice, 2 & 12 once)  
✅ No number on desert  
✅ Valid hexagon layout  
✅ Proper port placement  

## 🎛️ Control Panel

### Generate Section
- **New Board** - Generate a random board
- **Balanced** - Find most balanced board (iterative search)

### Shuffle Section
- **Resources** - Shuffle resource positions (keep numbers)
- **Numbers** - Shuffle number tokens (keep resources)
- **Both** - Complete board re-randomization
- **Desert** - Move desert to random position

### Statistics
- **Balance Score** - Fairness metric (0-100)
- **Resource Distribution** - Count of each resource type
- **Number Distribution** - High (6,8) and Low (2,12) probability counts

## 🔧 Technical Details

### Browser Compatibility
- Chrome/Edge: Full support
- Firefox: Full support
- Safari: Full support
- Mobile browsers: Full responsive support

### Image Loading
- Images are loaded from local `images/` folder
- Automatic fallback to colors if images fail
- Cross-origin handling for compatibility
- Optimized for fast loading

### Canvas Rendering
- 800x950 resolution for clarity
- Hexagon clipping for perfect shapes
- Gradient borders for authenticity
- Shadow effects on tokens
- Smooth animations (400ms shuffle)

## 📖 Usage Examples

### Generate and Display
```
1. Open catan_board_ultimate.html
2. Click "New Board"
3. View instantly rendered board with official textures
```

### Create Balanced Game
```
1. Open catan_board_ultimate.html
2. Click "Balanced"
3. View balance score (should be 95+)
4. Ready for competitive play
```

### Shuffle for Variety
```
1. Start with a generated board
2. Click "Resources Only" for new trading dynamics
3. Click "Numbers Only" to change probability
4. Click "Both" for complete new board
```

## 🎯 Game Rules Reference

### Resource Distribution
- 4 Wheat, 4 Sheep, 4 Wood (common resources)
- 3 Brick, 3 Ore (scarce resources)
- 1 Desert (no resource)

### Number Distribution
- 6 & 8: Most common (2 each)
- 3, 4, 5, 9, 10, 11: Standard (2 each)
- 2 & 12: Least common (1 each)
- 7: Never used (triggers robber)

### Ports (8 Total)
- 4 × Generic 3:1 ports
- 1 × Wood port (2:1)
- 1 × Wheat port (2:1)
- 1 × Sheep port (2:1)
- 1 × Brick port (2:1)
- 1 × Ore port (2:1)

## 🐛 Troubleshooting

### Images not loading?
- Verify `images/` folder exists with all 6 JPG files
- Check file names match exactly (lowercase)
- Ensure HTML file is in the same directory as `images/` folder
- Check browser console for error messages

### Board not displaying?
- Try refreshing the page (F5)
- Clear browser cache
- Try a different browser
- Check console for JavaScript errors

### Slow performance?
- Close other browser tabs
- Clear browser cache
- On older devices, may take 1-2 seconds to render

## 📝 License

This Catan Board Generator is a fan-created tool for the board game Catan.
Catan is a trademark of KOSMOS.

## 🎓 Learn More

See `CATAN_GENERATOR_GUIDE.md` for:
- Detailed API documentation
- Python backend examples
- Fairness metrics explanation
- Constraint validation details
- Advanced usage scenarios

---

**Ready to generate your next Catan board?** Open `catan_board_ultimate.html` and start playing! 🏝️🎲# Catan-Board-Generator
