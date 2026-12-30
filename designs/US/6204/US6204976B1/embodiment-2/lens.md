# Projection zoom lens, 13 elements, 1 to 1.2043 mm

- lens: US6204976B1/embodiment-2
- source: US6204976B1
- example: Table 2 in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2043
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with liquid crystal displays by Fuji Photo Optical Co., Ltd.. It has 13
elements in four groups; the first and the last group stand still. The picture side is on the left,
the displays behind the color combining prism on the right.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d12 | d15 | d26 |
|---|---|---|---|---|---|
| 1 | 1 | 0.259 | 0.514 | 0.049 | 0.1878427 |
| 2 | 1.1038 | 0.197 | 0.402 | 0.223 | 0.187929 |
| 3 | 1.2043 | 0.148 | 0.287 | 0.386 | 0.1881268 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.587 | 0.204 | 1.8061 / 40.9 | element 1 |
| 2 | -38.599 | 0.007 | air |  |
| 3 | 1.907 | 0.082 | 1.62041 / 60.4 | element 2 |
| 4 | 0.669 | 0.291 | air |  |
| 5 | -1.676 | 0.075 | 1.497 / 81.6 | element 3 |
| 6 | 0.997 | d6 | air |  |
| 7 | 1.242 | 0.187 | 1.74077 / 27.8 | element 4 |
| 8 | -2.62 | 0.072 | air |  |
| 9 | -0.955 | 0.052 | 1.84666 / 23.9 | element 5 |
| 10 | -2.456 | 0.006 | air |  |
| 11 | -4.424 | 0.127 | 1.7432 / 49.3 | element 6 |
| 12 | -1.11 | d12 | air |  |
| 13 | 1.997 | 0.228 | 1.713 / 53.9 | element 7 |
| 14 | -0.812 | 0.052 | 1.64769 / 33.8 | element 8 |
| 15 | 13.325 | d15 | air |  |
| 16 | 4.201 | 0.067 | 1.84666 / 23.9 | element 9 |
| 17 | 1.109 | 0.223 | air |  |
| 18 | -0.49 | 0.086 | 1.84666 / 23.9 | element 10 |
| 19 | -0.598 | 0.006 | air |  |
| 20 | 18.073 | 0.41 | 1.62041 / 60.3 | element 11 |
| 21 | -0.657 | 0.063 | 1.84666 / 23.9 | element 12 |
| 22 | -1.208 | 0.006 | air |  |
| 23 | 3.033 | 0.233 | 1.84666 / 23.9 | element 13 |
| 24 | -3.13 | 0.299 | air |  |
| 25 | infinity | 1.15 | 1.51633 / 64.1 | color combining prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Table 2 in text.md |
| f_group_1 | focal length of group 1 | surfaces 1 to 6 | -0.98 | mm | 0.0065 | printed | Table 2 in text.md |
| f_group_2 | focal length of group 2 | surfaces 7 to 12 | 1.23 | mm | 0.0065 | printed | Table 2 in text.md |
| f_group_3 | focal length of group 3 | surfaces 13 to 15 | 2.58 | mm | 0.0065 | printed | Table 2 in text.md |
| f_group_4 | focal length of group 4 | surfaces 16 to 26 | 1.6 | mm | 0.0065 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1 at the wide-angle end. The other focal lengths are
  calculated.
- The patent prints the focal lengths of the four lens groups; they follow from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
