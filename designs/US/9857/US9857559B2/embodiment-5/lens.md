# Miniature camera lens, 6 elements, 5.42 mm, f/2.4

- lens: US9857559B2/embodiment-5
- source: US9857559B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.42
- f_number: 2.4
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 5.42 mm at f/2.4, with a half field of 22 degrees.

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
- Half field: 22.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.418 | air | stop |
| 2 | 1.655 | 0.601 | 1.535 / 55.7 | element 1, asphere |
| 3 | 6.736 | 0.071 | air | asphere |
| 4 | 10.246 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.071 | 0.598 | air | asphere |
| 6 | 1.631 | 0.551 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.473 | 0.549 | air | asphere |
| 8 | -2.305 | 0.2 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.717 | 0.2 | air | asphere |
| 10 | 3.315 | 0.238 | 1.544 / 55.9 | element 5, asphere |
| 11 | 3.251 | 0.632 | air | asphere |
| 12 | -1.804 | 0.806 | 1.535 / 55.7 | element 6, asphere |
| 13 | -6.679 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.147 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.43616 | -1.222E-02 | -2.322E-02 | 5.7066E-02 | -9.6752E-02 | 6.7099E-02 | -1.9418E-02 |
| 3 | -1 | -8.841E-02 | 1.5973E-01 | -6.1857E-02 | -1.6488E-01 | 2.0231E-01 | -6.8664E-02 |
| 4 | 13.577 | -1.7082E-01 | 3.583E-01 | -2.7622E-01 | -7.0033E-03 | 1.3979E-01 | -5.8961E-02 |
| 5 | -12.145 | -8.0685E-02 | 2.5427E-01 | -2.0426E-01 | 5.3188E-02 | 5.1809E-02 | -3.1468E-02 |
| 6 | -2.924 | -1.5974E-02 | 1.8284E-02 | -2.7264E-02 | 5.5564E-02 | -4.6149E-02 | 1.6014E-02 |
| 7 | -1 | -7.4788E-02 | -5.3216E-02 | 2.6338E-02 | -4.054E-05 | -2.0941E-02 | 1.3043E-02 |
| 8 | 1.4461 | 1.6807E-01 | -3.9083E-01 | 4.5244E-01 | -3.5241E-01 | 1.4616E-01 | -3.5575E-02 |
| 9 | 1.8665 | 9.3275E-02 | -1.5366E-01 | 1.8712E-01 | -7.7037E-02 | 1.3536E-02 | -1.3044E-02 |
| 10 | -50 | -3.5624E-01 | 4.4013E-02 | -3.2451E-02 | 3.9325E-02 | 2.9391E-03 | -7.4786E-03 |
| 11 | -47.148 | -2.9584E-01 | 5.6045E-02 | 1.1562E-02 | -1.4446E-02 | 1.5624E-02 | -1.7771E-03 |
| 12 | -1.2183 | -1.2495E-01 | 1.5797E-02 | 1.5745E-03 | 5.8587E-03 | -1.5646E-02 | 7.36E-03 |
| 13 | 4.093 | -1.3358E-01 | 4.5014E-02 | -8.0235E-03 | -5.7257E-04 | 3.8901E-05 | 7.0461E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.42 | mm | 0.0217 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.94 | mm | 0.0315 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.84 | mm | 0.0547 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.15 | mm | 0.0572 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -33.76 | mm | 0.27 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1006.78 | mm | 8.05 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated 997.777): nearly powerless lens (1006.78), the rounded
  radii and index give 997.8.
