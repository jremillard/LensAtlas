# Zoom projection lens, 14 elements, 1 to 1.2646 mm, f/1.74

- lens: US6480340B1/embodiment-2
- source: US6480340B1
- example: Table II, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2646
- f_number: 1.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 14
elements with spherical surfaces only. The focal length is 1 to 1.2646 mm. The table gives 3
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
| 1 | 1 | 1.74 | 0.24813 | 0.62723 | 0.25188 | 0.20833 | 0.06404514 |
| 2 | 1.1251 | not given | 0.18003 | 0.46595 | 0.43824 | 0.25065 | 0.0654121 |
| 3 | 1.2646 | not given | 0.12543 | 0.28551 | 0.51793 | 0.406 | 0.06851878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.1993 | 0.18389 | 1.5168 / 64.2 | element 1 |
| 2 | -4.2041 | 0.02931 | air |  |
| 3 | 4.2364 | 0.05909 | 1.58913 / 61.1 | element 2 |
| 4 | 0.8228 | 0.50953 | air |  |
| 5 | -0.9007 | 0.04727 | 1.54072 / 47.2 | element 3 |
| 6 | 2.1948 | d6 | air |  |
| 7 | 9.0165 | 0.17668 | 1.71301 / 53.9 | element 4 |
| 8 | -1.398 | 0.0059 | air |  |
| 9 | 1.7331 | 0.17145 | 1.83482 / 42.7 | element 5 |
| 10 | -3.387 | 0.00951 | air |  |
| 11 | -2.8306 | 0.0453 | 1.51823 / 58.9 | element 6 |
| 12 | 3.4714 | d12 | air |  |
| 13 | 8.4992 | 0.14272 | 1.80401 / 46.6 | element 7 |
| 14 | -1.1282 | 0.03939 | 1.80519 / 25.4 | element 8 |
| 15 | -2.8027 | d15 | air |  |
| 16 | 1.3338 | 0.11136 | 1.785914 / 44.2 | element 9 |
| 17 | -3.7548 | 0.03348 | 1.6477 / 33.8 | element 10 |
| 18 | 0.8701 | d18 | air |  |
| 19 | -0.7419 | 0.04136 | 1.84667 / 23.9 | element 11 |
| 20 | 1.2421 | 0.21769 | 1.62041 / 60.3 | element 12 |
| 21 | -1.057 | 0.13479 | air |  |
| 22 | 3.1202 | 0.17028 | 1.84667 / 23.9 | element 13 |
| 23 | -2.3038 | 0.08462 | air |  |
| 24 | 2.4306 | 0.1137 | 1.78591 / 44.2 | element 14 |
| 25 | -55.9712 | 0.15 | air |  |
| 26 | infinity | 0.84229 | 1.51633 / 64.1 | prism as one block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table II, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens at the wide end | surfaces 1 to 6 | -0.75 |  | 0.011 | printed | below table 2 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at the wide end | surfaces 7 to 12 | 1.01 |  | 0.011 | printed | below table 2 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at the wide end | surfaces 19 to 27 | 1.55 |  | 0.011 | printed | below table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the index of the third lens is printed as 1.54702 with Abbe number 47.2.
  No such glass is known; 1.54072 / 47.2 is a common one (two digits swapped). With it the first
  group gets the printed focal length.
- **Doubtful values:** with the printed numbers the image moves by 0.0045 between the three
  positions. The spaces of the wide position add up to 0.0007 more than the others, so one of them,
  or another number, is misprinted.
- The numbers are for a focal length of 1 at the wide end, as the printed ratios of the group focal
  lengths show. The distance to the screen is not printed; the lens is given here for a far screen.
- The F-number 1.74 is told in the text, for the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
