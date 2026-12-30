# Projection lens, 13 elements, 1 to 1.2998 mm

- lens: US6008952A/embodiment-3
- source: US6008952A
- example: TABLE III in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2998
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 1 to 1.2998 mm. The table gives 3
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
| 1 | 1 | 0.35253 | 0.29249 | 0.15139 | 0.25161 | -0.003451693 |
| 2 | 1.1397 | 0.21818 | 0.23522 | 0.28506 | 0.30957 | -0.003785583 |
| 3 | 1.2998 | 0.09516 | 0.16985 | 0.4503 | 0.33272 | -0.004168407 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2446 | 0.218 | 1.5168 / 64.2 | element 1 |
| 2 | 32.2718 | 0.00589 | air |  |
| 3 | 4.3266 | 0.08018 | 1.70154 / 41.1 | element 2 |
| 4 | 0.6482 | 0.23409 | air |  |
| 5 | -2.3634 | 0.05475 | 1.497 / 81.6 | element 3 |
| 6 | 0.8952 | 0.11344 | air |  |
| 7 | 1.04 | 0.08605 | 1.84666 / 23.8 | element 4 |
| 8 | 1.8296 | d8 | air |  |
| 9 | 19.5211 | 0.08769 | 1.7433 / 49.2 | element 5 |
| 10 | -2.188 | 0.00589 | air |  |
| 11 | 1.6849 | 0.0846 | 1.713 / 53.9 | element 6 |
| 12 | 229.7953 | 0.33244 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -11.4184 | 0.10357 | 1.66672 / 48.3 | element 7 |
| 15 | -0.5906 | 0.04693 | 1.84666 / 23.8 | element 8 |
| 16 | -1.1471 | d16 | air |  |
| 17 | 1.155 | 0.04693 | 1.78472 / 25.7 | element 9 |
| 18 | 0.7215 | d18 | air |  |
| 19 | -0.4696 | 0.05475 | 1.78472 / 25.7 | element 10 |
| 20 | 8.1848 | 0.21733 | 1.713 / 53.9 | element 11 |
| 21 | -0.6579 | 0.00587 | air |  |
| 22 | -19.4137 | 0.08058 | 1.62041 / 60.4 | element 12 |
| 23 | -2.7318 | 0.00587 | air |  |
| 24 | 3.9431 | 0.15105 | 1.84666 / 23.8 | element 13 |
| 25 | -1.9859 | 0.47502 | air |  |
| 26 | infinity | 0.92418 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.002 | printed | TABLE III in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 8 |  | -1.23 | mm | 0.00984 | printed | ratios of the focal lengths to F, embodiment 3 in text.md |
| fg2 | focal length of lens group 2, surfaces 9 to 12 |  | 1.26 | mm | 0.0101 | printed | ratios of the focal lengths to F, embodiment 3 in text.md |
| fg3 | focal length of lens group 3, surfaces 14 to 16 |  | 2.61 | mm | 0.0209 | printed | ratios of the focal lengths to F, embodiment 3 in text.md |
| fg5 | focal length of lens group 5, surfaces 19 to 27 |  | 1.32 | mm | 0.0106 | printed | ratios of the focal lengths to F, embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are scaled so that the focal length at the wide end is 1, as the printed ratios F_1/F
  to F_5/F and the table show.
- The stop sits 0.33244 behind surface 12 and moves with the second lens group. It is an extra row
  here.
- The cemented faces r_14/r_15 and r_20/r_21 are printed twice, with a distance of 0. Here each is
  one surface.
- The last block (L_W) is the dichroic prism. The light goes from the image reducing side to the
  screen in use; the table runs from the screen side.
- The table was read by an AI from the text of the patent and traced before it was taken.
