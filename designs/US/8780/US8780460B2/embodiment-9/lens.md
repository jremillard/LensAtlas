# Miniature camera lens, 5 elements, 1.94 mm, f/2.52

- lens: US8780460B2/embodiment-9
- source: US8780460B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.94
- f_number: 2.52
- half_field_deg: 38.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 1.94 mm at f/2.52, with a half field of
38.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.23 | 0.302 | 1.542 / 62.9 | element 1, asphere |
| 2 | 2.076 | 0.045 | air | asphere |
| 3 | infinity | 0.026 | air | stop |
| 4 | 0.897 | 0.173 | 1.634 / 23.8 | element 2, asphere |
| 5 | 0.86 | 0.163 | air | asphere |
| 6 | 11.662 | 0.526 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.96 | 0.07 | air | asphere |
| 8 | -0.939 | 0.318 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.99 | 0.035 | air | asphere |
| 10 | 1.327 | 0.398 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.595 | 0.35 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.196 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0678 | 6.2604E-04 | 9.4298E-01 | -2.0235E+00 | 2.9709E+00 | 2.0347E+01 | -4.9175E+01 | 0 |
| 2 | -74.304 | -4.2117E-01 | 4.0818E+00 | -1.2289E+01 | 1.7887E+01 | -2.8924E+01 | -1.1655E+02 | 0 |
| 4 | -9.4874 | -1.0225E+00 | -6.7967E-01 | -2.4085E+00 | 1.7222E+01 | -7.4353E+01 | -8.4479E+02 | 0 |
| 5 | -5.883 | -5.1463E-01 | -2.4729E+00 | 6.75E+00 | -5.586E+00 | -8.1947E+01 | 5.275E+01 | 0 |
| 6 | 45.701 | -1.6576E-01 | 4.5943E-02 | 6.2559E-01 | -1.2737E+01 | 1.0958E+01 | 6.7437E+01 | -1.9271E+02 |
| 7 | -0.41176 | -5.0266E-01 | 1.8585E-01 | 1.5128E+00 | -8.9977E+00 | 2.9263E+00 | 1.5268E+01 | 0 |
| 8 | -6.1304 | -2.6646E-02 | -9.9251E-01 | 4.5818E+00 | -2.1954E+01 | 3.6835E+01 | -2.7561E+01 | -1.281E+01 |
| 9 | -2.8829 | 2.9081E-01 | 1.4717E+00 | -5.3926E+00 | 8.9578E+00 | -8.2153E+00 | 3.7951E+00 | -6.1405E-01 |
| 10 | -1.53582 | -1.82932E+00 | 4.39222E+00 | -7.89378E+00 | 1.05597E+01 | -8.94799E+00 | 4.1545E+00 | -8.04498E-01 |
| 11 | -4.6881 | -7.1901E-01 | 1.3393E+00 | -1.9902E+00 | 1.9983E+00 | -1.3039E+00 | 4.9107E-01 | -7.8937E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.94 | mm | 0.00776 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.94 | mm | 0.0395 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 41.56 | mm | 0.332 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.65 | mm | 0.0132 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 20.28 | mm | 0.162 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 40.3903): very weak meniscus element, 3-decimal radii
  and thickness are too coarse (table 40.39, printed 41.56).
