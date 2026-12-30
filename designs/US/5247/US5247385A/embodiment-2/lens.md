# Color-corrected scan lens for a laser printer, two directions

- lens: US5247385A/embodiment-2
- source: US5247385A
- example: Embodiment 2, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, cylinder, toroid
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 21.89
- half_field_deg: 21.7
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
- Stop: 19.489 in front of surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.737 | 2.364 | 1.58200 / 35.3 |  |
| 2 | y: infinity, x: 25.795 | 1.913 | air |  |
| 3 | -442.102 | 4.06 | 1.49282 / 81.61 |  |
| 4 | -27.067 | 1.011 | air |  |
| 5 | infinity | 4.872 | 1.70400 / 53.85 |  |
| 6 | y: -53.052, x: -14.634 | 118.203 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| fy | focal length in y |  | 100 | mm | 0.2 | printed | header of the table (f_M) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens images the turning mirror onto the drum in the x direction, so a small tilt of a mirror
  facet does no harm. With a line of light on the mirror as the object, the image in x falls within
  0.02 mm of that in y.
- The table was read by an AI from the text of the patent and traced before it was taken.
