# Endoscope objective with a movable lens for far and near, 2.5483 and 2.4206 mm

- lens: US6327101B1/example-2
- source: US6327101B1
- example: Example 2, in text.md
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
- Field: image heights up to 3.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d10 | F-number |
|---|---|---|---|---|
| 1 | 15 | 1.2 | 1.757 | 12.853 |
| 2 | 5 | 0.29 | 2.667 | 13.412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | 1.88300 / 40.9 |  |
| 2 | 1.055 | 0.33 | air |  |
| 3 | 2.86 | 1.3 | 1.80518 / 25.4 |  |
| 4 | 6.23 | 0.06 | air |  |
| 5 | infinity | 0.04 | air | aperture stop |
| 6 | infinity | 1.1 | 1.71300 / 53.9 |  |
| 7 | -1.742 | d7 | air |  |
| 8 | infinity | 1.4 | 1.71300 / 53.9 |  |
| 9 | -1.901 | 0.5 | 1.80518 / 25.4 |  |
| 10 | -4.756 | d10 | air |  |
| 11 | infinity | 4.8 | 1.55919 / 53.9 |  |
| 12 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5483 | mm | 0.0101932 | printed | Table 2 |
| f_2 | focal length | position 2 | 2.4206 | mm | 0.0101932 | printed | Table 2 |
| f_front | focal length of surfaces 1 to 7 |  | 5.4117 | mm | 0.02 | printed | Table 2 (f_1) |
| f_back | focal length of surfaces 8 to 10 |  | 8.1245 | mm | 0.03 | printed | Table 2 (f_2) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints 6.557 as the thickness of the glass block. That is the sum of the block, 4.8, and
  the far space in front of it, 1.757: only with a block of 4.8 does the image fall on its back
  face, and it does so in both positions and in both examples.
- The size of the image is printed as 4.8 x 3.6.
- The table was read by an AI from the text of the patent and traced before it was taken.
