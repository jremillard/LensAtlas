# Projection lens, 13 elements, 1 to 1.4503 mm

- lens: US6008952A/embodiment-2
- source: US6008952A
- example: TABLE II in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.4503
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 1 to 1.4503 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d13 | d16 | d18 | d27 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.48683 | 0.39954 | 0.05073 | 0.23701 | 0.0005860707 |
| 2 | 1.2004 | 0.27472 | 0.31086 | 0.23602 | 0.35252 | 0.0006150715 |
| 3 | 1.4503 | 0.07963 | 0.20041 | 0.48808 | 0.406 | 0.0007986127 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1923 | 0.20745 | 1.5168 / 64.2 | element 1 |
| 2 | 40.7319 | 0.00591 | air |  |
| 3 | 5.127 | 0.08075 | 1.59551 / 39.2 | element 2 |
| 4 | 0.6505 | 0.20053 | air |  |
| 5 | -3.1903 | 0.05121 | 1.497 / 81.6 | element 3 |
| 6 | 0.802 | 0.13825 | air |  |
| 7 | 0.9387 | 0.07949 | 1.84666 / 23.8 | element 4 |
| 8 | 1.5018 | d8 | air |  |
| 9 | 10.4141 | 0.07732 | 1.7433 / 49.2 | element 5 |
| 10 | -2.3939 | 0.00589 | air |  |
| 11 | 1.6036 | 0.07285 | 1.713 / 53.9 | element 6 |
| 12 | 22.0389 | 0.2068 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -3.1039 | 0.09933 | 1.70154 / 41.1 | element 7 |
| 15 | -0.529 | 0.04727 | 1.84666 / 23.8 | element 8 |
| 16 | -1.1107 | d16 | air |  |
| 17 | 1.2369 | 0.0453 | 1.80518 / 25.5 | element 9 |
| 18 | 0.7618 | d18 | air |  |
| 19 | -0.4948 | 0.05121 | 1.78472 / 25.7 | element 10 |
| 20 | -9.2568 | 0.21183 | 1.713 / 53.9 | element 11 |
| 21 | -0.6645 | 0.00591 | air |  |
| 22 | 8.842 | 0.10399 | 1.62041 / 60.4 | element 12 |
| 23 | -2.8682 | 0.00591 | air |  |
| 24 | 4.2141 | 0.13326 | 1.84666 / 23.8 | element 13 |
| 25 | -2.6357 | 0.48672 | air |  |
| 26 | infinity | 0.93276 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.002 | printed | TABLE II in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 8 |  | -1.46 | mm | 0.0117 | printed | ratios of the focal lengths to F, embodiment 2 in text.md |
| fg2 | focal length of lens group 2, surfaces 9 to 12 |  | 1.26 | mm | 0.0101 | printed | ratios of the focal lengths to F, embodiment 2 in text.md |
| fg3 | focal length of lens group 3, surfaces 14 to 16 |  | 3.62 | mm | 0.029 | printed | ratios of the focal lengths to F, embodiment 2 in text.md |
| fg5 | focal length of lens group 5, surfaces 19 to 27 |  | 1.32 | mm | 0.0106 | printed | ratios of the focal lengths to F, embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are scaled so that the focal length at the wide end is 1, as the printed ratios F_1/F
  to F_5/F and the table show.
- The stop sits 0.2068 behind surface 12 and moves with the second lens group. It is an extra row
  here.
- The cemented faces r_14/r_15 and r_20/r_21 are printed twice, with a distance of 0. Here each is
  one surface.
- The last block (L_W) is the dichroic prism. The light goes from the image reducing side to the
  screen in use; the table runs from the screen side.
- D_2/F is printed as 0.34. The table gives 0.40 between the stop and the third group.
- The table was read by an AI from the text of the patent and traced before it was taken.
