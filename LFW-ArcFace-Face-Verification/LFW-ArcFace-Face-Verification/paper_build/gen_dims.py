"""Write dims.json (pixel sizes of the figures) used by build.js."""
import glob, json
from PIL import Image
json.dump({f.split("/")[-1]: Image.open(f).size for f in glob.glob("../figures/*.png")}, open("dims.json", "w"))
