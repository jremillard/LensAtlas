# Wide-angle lens for video camera or projector, 8 elements, f/2.53

- lens: US5666228A/table-7
- source: US5666228A
- example: Table 7 in text.md
- type: projection lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.99998
- f_number: 2.53
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Retrofocus type lens". It has 8
elements and 4 aspheric surfaces. The focal length is 0.99998 mm at f/2.53, with a half field of
41.5 degrees.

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
| 1 | 3.3969 | 0.1771 | 1.491 / 57.6 | element 1, asphere |
| 2 | 1.6556 | 0.561 | air | asphere |
| 3 | 3.2256 | 0.1414 | 1.67 / 47.3 | element 2 |
| 4 | 0.9102 | 0.7181 | air |  |
| 5 | 4.2475 | 0.5347 | 1.8467 / 23.9 | element 3 |
| 6 | -1.2256 | 0.1521 | 1.7234 / 38 | element 4 |
| 7 | 16.4249 | 0.945 | air |  |
| 8 | -1.9963 | 0.1895 | 1.491 / 57.6 | element 5, asphere |
| 9 | -1.426 | 0.0506 | air | asphere |
| 10 | -4.5689 | 0.1114 | 1.8467 / 23.9 | element 6 |
| 11 | 2.1266 | 0.709 | 1.4875 / 70.2 | element 7 |
| 12 | -1.4243 | 0.0101 | air |  |
| 13 | 6.261 | 0.6713 | 1.5891 / 61.2 | element 8 |
| 14 | -1.9435 | 0.3 | air |  |
| 15 | infinity | 2.0724 | 1.5163 / 64.1 | glass block, as of a color prism |
| 16 | infinity | 0.7153708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.988E-02 | -9.591E-03 | 2.912E-03 | 6.819E-05 |
| 2 | 0 | 5.205E-02 | 1.148E-02 | -5.489E-03 | -5.497E-03 |
| 8 | 0 | -6.388E-02 | 1.245E-03 | -1.762E-04 | -1.444E-03 |
| 9 | 0 | 8.392E-02 | 2.201E-03 | -1.144E-03 | -1.502E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_f1_f5 | focal length of the first lens (surfaces 1 and 2) divided by that of the fifth lens (surfaces 8 and 9) |  | -0.74 |  | 0.01 | printed | Table 8 in text.md |
| ratio_group_1_2 | focal length of the first group (surfaces 1 to 7) divided by that of the second group (surfaces 8 to 14) |  | -1.92 |  | 0.045 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are for the focal length 1 mm, as in the patent. The patent does not print the focal
  length; it follows as 1.0000 mm.
- The patent prints the ratios of the focal lengths: first to fifth lens -0.74, first to second
  group -1.92. The table gives the same.
- K of the patent is 1.0000 for all aspheric surfaces and stands for a sphere (1 + K).
- The table was read by an AI from the text of the patent and traced before it was taken.
