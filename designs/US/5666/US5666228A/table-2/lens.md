# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-2
- source: US5666228A
- example: Table 2 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.53
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 1 mm at f/2.53, with a half field of 41.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.756 | 0.177 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.8225 | 0.5359 | air | asphere |
| 3 | 3.2091 | 0.1416 | 1.7015 / 41.2 | element 2 |
| 4 | 0.9876 | 0.7469 | air |  |
| 5 | 6.2706 | 0.1517 | 1.6385 / 55.4 | element 3 |
| 6 | 1.4232 | 0.1012 | air |  |
| 7 | 1.6504 | 0.4801 | 1.8052 / 25.4 | element 4 |
| 8 | -11.1014 | 0.9478 | air |  |
| 9 | -3.532 | 0.2752 | 1.491 / 57.6 | element 5, asphere |
| 10 | -1.6833 | 0.0506 | air | asphere |
| 11 | -3.2261 | 0.1112 | 1.8467 / 23.9 | element 6 |
| 12 | 2.1954 | 0.6073 | 1.4875 / 70.2 | element 7 |
| 13 | -1.5387 | 0.0101 | air |  |
| 14 | 6.4769 | 0.5763 | 1.6204 / 60.3 | element 8 |
| 15 | -1.8901 | 0.3 | air |  |
| 16 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 17 | infinity | 0.7346051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.797E-02 | -7.981E-03 | 2.551E-03 | -1.519E-04 |
| 2 | 0 | 5.411E-02 | 1.086E-02 | -5.168E-03 | -5.072E-03 |
| 9 | 0 | -5.983E-02 | 5.308E-04 | -2.428E-04 | -1.218E-03 |
| 10 | 0 | 8.124E-02 | 2.803E-03 | -9.153E-04 | -1.242E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 9 and 10) |  | -1.19 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 8) divided by that of the second group (surfaces 9 to 15) |  | -2.3 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -1.19, first to second
  group -2.3. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.
