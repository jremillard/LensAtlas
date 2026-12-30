# Color-corrected scan lens for a laser printer, two directions

- lens: US5247385A/embodiment-14
- source: US5247385A
- example: Embodiment 14, in text.md
- type: laser scanning lens
- elements: 2
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.78
- reading: AI

## Description

An f-theta lens for a laser printer: the spot runs evenly over the drum while the mirror wheel
turns. A strongly curved last surface in the other direction corrects tilted mirror facets. The
lenses are chosen so that small jumps of the laser color do not move the spot. By Ricoh.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is for light of 780 nm. The Abbe number is that of the d line.
- Toroid and cylinder: the radius cell gives the radius in the y-z plane (scan direction) and in the x-z plane.

## System

- Object at infinity.
- Stop: 6.013 in front of surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 58.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -151.089 | 5.673 | 1.78564 / 25.5 |  |
| 2 | y: infinity, x: 51.431 | 11.572 | air |  |
| 3 | y: infinity, x: -51.431 | 6.807 | 1.59633 / 60.7 |  |
| 4 | y: -43.111, x: -10.159 | 109.8851 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y |  | 100 | mm | 0.2 | printed | header of the table (f_M) |
| f_ratio | focal length of the whole lens in y divided by that of the second element |  | 1.383 |  | 0.004 | printed | header of the table (f_M/f_2M) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens images the turning mirror onto the drum in the x direction, so a small tilt of a mirror
  facet does no harm. With a line of light on the mirror as the object, the image in x falls within
  0.01 mm of that in y.
- Field: the text says that the plots of the color error are for an image height of 0.58 times the
  focal length in the direction of the scan, which is 100. It is the largest height that the
  patent names.
- The table was read by an AI from the text of the patent and traced before it was taken.
