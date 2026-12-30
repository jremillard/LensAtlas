# Zoom projection lens, 14 elements, 1 to 1.2621 mm, f/1.74

- lens: US6480340B1/embodiment-1
- source: US6480340B1
- example: Table I, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2621
- f_number: 1.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 14
elements with spherical surfaces only. The focal length is 1 to 1.2621 mm. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d12 | d15 | d18 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.74 | 0.29709 | 0.81786 | 0.16022 | 0.26147 | 0.1283373 |
| 2 | 1.1219 | not given | 0.20199 | 0.70037 | 0.36905 | 0.26522 | 0.1283292 |
| 3 | 1.2621 | not given | 0.12441 | 0.55535 | 0.52579 | 0.33092 | 0.1284836 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.4097 | 0.19098 | 1.5168 / 64.2 | element 1 |
| 2 | -4.6434 | 0.00592 | air |  |
| 3 | 2.8912 | 0.05916 | 1.58913 / 61.1 | element 2 |
| 4 | 0.8018 | 0.3665 | air |  |
| 5 | -1.0893 | 0.04733 | 1.54072 / 47.2 | element 3 |
| 6 | 2.4663 | d6 | air |  |
| 7 | -9.3255 | 0.13158 | 1.71301 / 53.9 | element 4 |
| 8 | -1.4287 | 0.15167 | air |  |
| 9 | 1.6782 | 0.15382 | 1.83481 / 42.7 | element 5 |
| 10 | -3.4423 | 0.01383 | air |  |
| 11 | -2.5424 | 0.04536 | 1.51823 / 58.9 | element 6 |
| 12 | 2.7529 | d12 | air |  |
| 13 | 6.3113 | 0.16004 | 1.80401 / 46.6 | element 7 |
| 14 | -1.0677 | 0.03944 | 1.80519 / 25.4 | element 8 |
| 15 | -2.5112 | d15 | air |  |
| 16 | 1.2142 | 0.1358 | 1.78591 / 44.2 | element 9 |
| 17 | -3.7548 | 0.03353 | 1.6477 / 33.8 | element 10 |
| 18 | 0.7941 | d18 | air |  |
| 19 | -0.7641 | 0.04141 | 1.84667 / 23.9 | element 11 |
| 20 | 1.5141 | 0.25128 | 1.62041 / 60.3 | element 12 |
| 21 | -1.0889 | 0.00671 | air |  |
| 22 | 3.0799 | 0.19114 | 1.84667 / 23.9 | element 13 |
| 23 | -1.9771 | 0.00592 | air |  |
| 24 | 2.5983 | 0.08118 | 1.78591 / 44.2 | element 14 |
| 25 | 8.7038 | 0.2 | air |  |
| 26 | infinity | 0.84408 | 1.51633 / 64.1 | prism as one block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table I, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens at the wide end | surfaces 1 to 6 | -0.95 |  | 0.011 | printed | below table 1 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at the wide end | surfaces 7 to 12 | 1.29 |  | 0.011 | printed | below table 1 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at the wide end | surfaces 19 to 27 | 1.74 |  | 0.011 | printed | below table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprints corrected:** the index of the third lens is printed as 1.54702 with Abbe number 47.2.
  No such glass is known; 1.54072 / 47.2 is a common one (two digits swapped). With it the first
  group gets the printed focal length. The radius of surface 18 is printed as 0.7641, the same
  number as surface 19 has. With 0.7941 the focal length becomes 1.002 instead of 1.021 and the
  image stays at the same place at all three positions to 0.00015 (with 0.7641 it moves by 0.0037).
- The numbers are for a focal length of 1 at the wide end, as the printed ratios of the group focal
  lengths show. The distance to the screen is not printed; the lens is given here for a far screen.
- The F-number 1.74 is told in the text, for the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
