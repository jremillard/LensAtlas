# Projection lens, 13 elements, 1 to 1.3798 mm

- lens: US6008952A/embodiment-1
- source: US6008952A
- example: TABLE I in text.md
- type: projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.3798
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens system". It has 13
elements with spherical surfaces only. The focal length is 1 to 1.3798 mm. The table gives 3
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

| position | focal length | d8 | d12 | d16 | d18 | d27 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.39616 | 0.21803 | 0.14005 | 0.22253 | 0.000319943 |
| 2 | 1.1699 | 0.22796 | 0.1613 | 0.26279 | 0.32472 | 0.0003557615 |
| 3 | 1.3798 | 0.06659 | 0.09282 | 0.43604 | 0.38132 | 0.0003927972 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1021 | 0.18787 | 1.5168 / 64.2 | element 1 |
| 2 | 38.3647 | 0.00536 | air |  |
| 3 | 5.0385 | 0.07697 | 1.58144 / 40.9 | element 2 |
| 4 | 0.5989 | 0.19372 | air |  |
| 5 | -2.6629 | 0.04881 | 1.497 / 81.6 | element 3 |
| 6 | 0.7502 | 0.1384 | air |  |
| 7 | 0.9125 | 0.07646 | 1.84666 / 23.8 | element 4 |
| 8 | 1.5435 | d8 | air |  |
| 9 | 8.1098 | 0.07462 | 1.7433 / 49.2 | element 5 |
| 10 | -2.3253 | 0.00563 | air |  |
| 11 | 1.6822 | 0.06794 | 1.713 / 53.9 | element 6 |
| 12 | 51.626 | d12 | air |  |
| 13 | infinity | 0.31164 | air | stop |
| 14 | -4.5885 | 0.09928 | 1.65844 / 50.8 | element 7 |
| 15 | -0.5298 | 0.04506 | 1.84666 / 23.8 | element 8 |
| 16 | -1.0245 | d16 | air |  |
| 17 | 1.1503 | 0.03755 | 1.78472 / 25.7 | element 9 |
| 18 | 0.7149 | d18 | air |  |
| 19 | -0.463 | 0.04881 | 1.78472 / 25.7 | element 10 |
| 20 | -6.2404 | 0.19724 | 1.713 / 53.9 | element 11 |
| 21 | -0.623 | 0.00536 | air |  |
| 22 | -5.2543 | 0.08069 | 1.5168 / 64.2 | element 12 |
| 23 | -1.8611 | 0.00563 | air |  |
| 24 | 2.9431 | 0.14215 | 1.84666 / 23.8 | element 13 |
| 25 | -2.4311 | 0.43637 | air |  |
| 26 | infinity | 0.88911 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.002 | printed | TABLE I in text.md |
| fg1 | focal length of lens group 1, surfaces 1 to 8 |  | -1.38 | mm | 0.011 | printed | ratios of the focal lengths to F, embodiment 1 in text.md |
| fg3 | focal length of lens group 3, surfaces 14 to 16 |  | 2.93 | mm | 0.0234 | printed | ratios of the focal lengths to F, embodiment 1 in text.md |
| fg5 | focal length of lens group 5, surfaces 19 to 27 |  | 1.32 | mm | 0.0106 | printed | ratios of the focal lengths to F, embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are scaled so that the focal length at the wide end is 1, as the printed ratios F_1/F
  to F_5/F and the table show.
- The stop sits 0.31164 in front of surface 13 and moves with the third lens group. It is an extra
  row here.
- The cemented faces r_14/r_15 and r_20/r_21 are printed twice, with a distance of 0. Here each is
  one surface.
- The last block (L_W) is the dichroic prism. The light goes from the image reducing side to the
  screen in use; the table runs from the screen side.
- F_2/F is printed as 1.12. The table gives 1.22.
- The table was read by an AI from the text of the patent and traced before it was taken.
