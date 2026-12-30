# Projection zoom lens, 13 elements, 1 to 1.1989 mm

- lens: US6204976B1/embodiment-1
- source: US6204976B1
- example: Table 1 in text.md
- type: projection zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.1989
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
| 1 | 1 | 0.228 | 0.266 | 0.034 | 0.1932197 |
| 2 | 1.0992 | 0.18 | 0.175 | 0.173 | 0.193936 |
| 3 | 1.1989 | 0.144 | 0.083 | 0.301 | 0.1935566 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.584 | 0.173 | 1.7725 / 49.6 | element 1 |
| 2 | -5.584 | 0.007 | air |  |
| 3 | 2.823 | 0.05 | 1.48749 / 70.2 | element 2 |
| 4 | 0.778 | 0.312 | air |  |
| 5 | -1.225 | 0.043 | 1.71736 / 29.5 | element 3 |
| 6 | 1.811 | d6 | air |  |
| 7 | -64.977 | 0.16 | 1.84666 / 23.9 | element 4 |
| 8 | -1.631 | 0.007 | air |  |
| 9 | 1.163 | 0.185 | 1.834 / 37.2 | element 5 |
| 10 | 89.027 | 0.21 | air |  |
| 11 | 24.256 | 0.04 | 1.48749 / 70.2 | element 6 |
| 12 | 1.073 | d12 | air |  |
| 13 | 0.945 | 0.04 | 1.84666 / 23.9 | element 7 |
| 14 | 0.663 | 0.217 | 1.48749 / 70.2 | element 8 |
| 15 | -2.115 | d15 | air |  |
| 16 | 1.291 | 0.032 | 1.84666 / 23.9 | element 9 |
| 17 | 0.816 | 0.27 | air |  |
| 18 | -0.546 | 0.047 | 1.84666 / 23.9 | element 10 |
| 19 | 4.097 | 0.276 | 1.58913 / 61.1 | element 11 |
| 20 | -0.757 | 0.007 | air |  |
| 21 | 21.038 | 0.242 | 1.7725 / 49.6 | element 12 |
| 22 | -1.347 | 0.007 | air |  |
| 23 | 4.006 | 0.188 | 1.84666 / 23.9 | element 13 |
| 24 | -4.006 | 0.288 | air |  |
| 25 | infinity | 1.109 | 1.51633 / 64.1 | color combining prism |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Table 1 in text.md |
| f_group_1 | focal length of group 1 | surfaces 1 to 6 | -0.85 | mm | 0.0065 | printed | Table 1 in text.md |
| f_group_2 | focal length of group 2 | surfaces 7 to 12 | 1.04 | mm | 0.0065 | printed | Table 1 in text.md |
| f_group_3 | focal length of group 3 | surfaces 13 to 15 | 1.73 | mm | 0.0065 | printed | Table 1 in text.md |
| f_group_4 | focal length of group 4 | surfaces 16 to 26 | 1.38 | mm | 0.0065 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1 at the wide-angle end. The other focal lengths are
  calculated.
- The patent prints the focal lengths of the four lens groups; they follow from the table.
- The text prints the glass 1.51633 / 64.1 at surface 24 too. The space behind surface 24 is taken
  as air: only so do the focal length 1 and the focal length 1.38 of the last group follow, and the
  other two embodiments have air there.
- The table was read by an AI from the text of the patent and traced before it was taken.
