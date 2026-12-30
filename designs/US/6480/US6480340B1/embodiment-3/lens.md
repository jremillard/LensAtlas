# Zoom projection lens, 14 elements, 1 to 1.2629 mm, f/1.74

- lens: US6480340B1/embodiment-3
- source: US6480340B1
- example: Table III, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.2629
- f_number: 1.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 14
elements with spherical surfaces only. The focal length is 1 to 1.2629 mm. The table gives 3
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
| 1 | 1 | 1.74 | 0.2958 | 0.7116 | 0.23395 | 0.23772 | 0.1228781 |
| 2 | 1.1226 | not given | 0.21731 | 0.5745 | 0.40291 | 0.28435 | 0.1228858 |
| 3 | 1.2629 | not given | 0.15354 | 0.41114 | 0.52145 | 0.39293 | 0.1228978 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.9443 | 0.22448 | 1.5168 / 64.2 | element 1 |
| 2 | -5.282 | 0.0051 | air |  |
| 3 | 3.9651 | 0.05913 | 1.58913 / 61.1 | element 2 |
| 4 | 0.8111 | 0.36873 | air |  |
| 5 | -1.0965 | 0.0473 | 1.54072 / 47.2 | element 3 |
| 6 | 2.1377 | d6 | air |  |
| 7 | -11.7578 | 0.13973 | 1.71301 / 53.9 | element 4 |
| 8 | -1.5488 | 0.05637 | air |  |
| 9 | 1.5644 | 0.19334 | 1.83482 / 42.7 | element 5 |
| 10 | -3.0713 | 0.01208 | air |  |
| 11 | -2.4476 | 0.04533 | 1.51823 / 58.9 | element 6 |
| 12 | 2.4476 | d12 | air |  |
| 13 | 4.3519 | 0.13067 | 1.80401 / 46.6 | element 7 |
| 14 | -1.2464 | 0.03942 | 1.80519 / 25.4 | element 8 |
| 15 | -3.3133 | d15 | air |  |
| 16 | 1.3619 | 0.12298 | 1.78591 / 44.2 | element 9 |
| 17 | -2.4685 | 0.0335 | 1.6477 / 33.8 | element 10 |
| 18 | 0.8534 | d18 | air |  |
| 19 | -0.7258 | 0.04139 | 1.84667 / 23.9 | element 11 |
| 20 | 1.7011 | 0.25779 | 1.62041 / 60.3 | element 12 |
| 21 | -1.0055 | 0.00591 | air |  |
| 22 | 3.5664 | 0.18368 | 1.84667 / 23.9 | element 13 |
| 23 | -2.0647 | 0.03666 | air |  |
| 24 | 2.6127 | 0.10899 | 1.78591 / 44.2 | element 14 |
| 25 | infinity | 0.2 | air |  |
| 26 | infinity | 0.84353 | 1.51633 / 64.1 | prism as one block |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table III, in text.md |
| f_group1 | focal length of group 1 divided by the focal length of the lens at the wide end | surfaces 1 to 6 | -0.93 |  | 0.011 | printed | below table 3 in text.md |
| f_group2 | focal length of group 2 divided by the focal length of the lens at the wide end | surfaces 7 to 12 | 1.24 |  | 0.011 | printed | below table 3 in text.md |
| f_group5 | focal length of group 5 divided by the focal length of the lens at the wide end | surfaces 19 to 27 | 1.54 |  | 0.011 | printed | below table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the index of the third lens is printed as 1.54702 with Abbe number 47.2.
  No such glass is known; 1.54072 / 47.2 is a common one (two digits swapped). With it the first
  group gets the printed focal length and the image stays at the same place at all three positions
  to 0.00002.
- The numbers are for a focal length of 1 at the wide end, as the printed ratios of the group focal
  lengths show. The distance to the screen is not printed; the lens is given here for a far screen.
- The F-number 1.74 is told in the text, for the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
