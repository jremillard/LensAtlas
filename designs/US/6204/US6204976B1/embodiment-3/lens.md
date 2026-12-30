# Projection zoom lens, 12 elements, 1 to 1.2067 mm

- lens: US6204976B1/embodiment-3
- source: US6204976B1
- example: Table 3 in text.md
- type: projection zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2067
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for projectors with liquid crystal displays by Fuji Photo Optical Co., Ltd.. It has 12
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

| position | focal length | d6 | d10 | d13 | d24 |
|---|---|---|---|---|---|
| 1 | 1 | 0.229 | 0.445 | 0.166 | 0.03016251 |
| 2 | 1.1061 | 0.166 | 0.335 | 0.339 | 0.03117326 |
| 3 | 1.2067 | 0.116 | 0.22 | 0.505 | 0.0293792 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.078 | 0.158 | 1.7725 / 49.6 | element 1 |
| 2 | -4.275 | 0.004 | air |  |
| 3 | 12.521 | 0.041 | 1.48749 / 70.4 | element 2 |
| 4 | 0.833 | 0.376 | air |  |
| 5 | -1.024 | 0.041 | 1.53172 / 48.8 | element 3 |
| 6 | 1.727 | d6 | air |  |
| 7 | 9.101 | 0.19 | 1.7433 / 49.2 | element 4 |
| 8 | -1.518 | 0.004 | air |  |
| 9 | 1.164 | 0.152 | 1.8061 / 40.7 | element 5 |
| 10 | 5.808 | d10 | air |  |
| 11 | 9.235 | 0.12 | 1.713 / 53.9 | element 6 |
| 12 | -1.177 | 0.031 | 1.84666 / 23.8 | element 7 |
| 13 | -2.647 | d13 | air |  |
| 14 | 1.361 | 0.031 | 1.84666 / 23.8 | element 8 |
| 15 | 0.915 | 0.338 | air |  |
| 16 | -0.567 | 0.041 | 1.84666 / 23.8 | element 9 |
| 17 | 1.902 | 0.291 | 1.60311 / 60.7 | element 10 |
| 18 | -0.762 | 0.004 | air |  |
| 19 | 4.857 | 0.182 | 1.84666 / 23.8 | element 11 |
| 20 | -2.201 | 0.004 | air |  |
| 21 | 2.254 | 0.243 | 1.8061 / 40.7 | element 12 |
| 22 | -5.337 | 0.226 | air |  |
| 23 | infinity | 0.883 | 1.51633 / 64.1 | color combining prism |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.006 | printed | Table 3 in text.md |
| f_group_1 | focal length of group 1 | surfaces 1 to 6 | -0.85 | mm | 0.0065 | printed | Table 3 in text.md |
| f_group_2 | focal length of group 2 | surfaces 7 to 10 | 0.89 | mm | 0.0065 | printed | Table 3 in text.md |
| f_group_3 | focal length of group 3 | surfaces 11 to 13 | 3.54 | mm | 0.0065 | printed | Table 3 in text.md |
| f_group_4 | focal length of group 4 | surfaces 14 to 24 | 1.28 | mm | 0.0065 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed for a focal length of 1 at the wide-angle end. The other focal lengths are
  calculated.
- The patent prints the focal lengths of the four lens groups; they follow from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
