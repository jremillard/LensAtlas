# Endoscope objective with a movable lens for far and near, 1.9207 and 1.7182 mm

- lens: US6327101B1/example-1
- source: US6327101B1
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The cemented second group moves to set the sharp zone near or far. A glass block (the prism in front
of the image sensor) follows. By Fuji Photo Optical.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Aperture: see the table.
- Field: image heights up to 2.25.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d10 | F-number |
|---|---|---|---|---|
| 1 | 12 | 1.6 | 0.638 | 10.862 |
| 2 | 1.758 | 0.1 | 2.138 | 11.332 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88300 / 40.9 |  |
| 2 | 0.832 | 0.5 | air |  |
| 3 | 3.125 | 1 | 1.80518 / 25.4 |  |
| 4 | infinity | 0.05 | air |  |
| 5 | infinity | 0 | air | aperture stop |
| 6 | infinity | 1.2 | 1.62041 / 60.3 |  |
| 7 | -1.594 | d7 | air |  |
| 8 | infinity | 1.3 | 1.62041 / 60.3 |  |
| 9 | -1.471 | 0.4 | 1.80518 / 25.4 |  |
| 10 | -3.033 | d10 | air |  |
| 11 | infinity | 4.7 | 1.55919 / 53.9 |  |
| 12 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.9207 | mm | 0.0076828 | printed | Table 1 |
| f_2 | focal length | position 2 | 1.7182 | mm | 0.0076828 | printed | Table 1 |
| f_back | focal length of surfaces 8 to 10 |  | 6.791 | mm | 0.03 | printed | Table 1 (f_2) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 5.338 as the thickness of the glass block. That is the sum of the block, 4.7, and
  the far space in front of it, 0.638: only with a block of 4.7 does the image fall on its back
  face, and it does so in both positions and in both examples.
- The text prints f_1 = 3.5592 for the front group. The table gives 3.5992, probably what was meant;
  the focal lengths of the whole fit to five digits.
- The size of the image is printed as 3.6 x 2.7.
- The table was read by an AI from the text of the patent and traced before it was taken.
