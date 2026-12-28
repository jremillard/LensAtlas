# Miniature camera lens, 4 elements, 1.82 mm, f/2.08

- lens: US8760776B2/embodiment-7
- source: US8760776B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.82
- f_number: 2.08
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
assembly having four lenses". It has 4 elements and 8 aspheric surfaces. The focal length is 1.82 mm
at f/2.08, with a half field of 35.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 0.74348 | 0.365 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.22685 | 0.162 | air | asphere |
| 4 | -100 | 0.2 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.1359 | 0.146 | air | asphere |
| 6 | -2.65267 | 0.418 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.40438 | 0.038 | air | asphere |
| 8 | 100 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | 0.42523 | 0.3 | air | asphere |
| 10 | infinity | 0.2 | 1.516 / 64.1 |  |
| 11 | infinity | 0.224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.41168 | 1.98137E-01 | 4.70461E-01 | 1.22314E+00 | 5.27564E+00 | 0 | 0 | 0 |
| 3 | -0.355182 | 1.99304E-01 | 1.49672E+00 | -8.7807E+00 | 7.14576E+01 | 0 | 0 | 0 |
| 4 | 1 | -2.32416E-01 | -3.43927E+00 | 6.5869E+00 | 8.56721E+01 | -2.20165E+02 | 0 | 0 |
| 5 | 50 | 1.99956E-01 | -2.89399E+00 | 5.22238E+00 | 0 | 0 | 0 | 0 |
| 6 | 22.458 | 6.69439E-01 | -1.56748E+00 | 4.54284E+01 | -3.93548E+02 | 1.62067E+03 | -3.42478E+03 | 2.8122E+03 |
| 7 | -4.22861 | -6.52138E-01 | 1.25802E+00 | 1.79997E+01 | -4.33713E+01 | -3.15132E+01 | 1.63717E+02 | -1.20649E+02 |
| 8 | 1 | -1.91545E+00 | 7.82245E+00 | -1.80499E+01 | 2.79175E+01 | -2.76037E+01 | 1.54821E+01 | -3.72149E+00 |
| 9 | -7.3821 | -1.23744E+00 | 3.76923E+00 | -8.56269E+00 | 1.28034E+01 | -1.21136E+01 | 6.476E+00 | -1.45981E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.82 | mm | 0.00728 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.82 | mm | 0.00656 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.79 | mm | 0.00632 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
