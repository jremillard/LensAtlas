# Miniature camera lens, 5 elements, 2.98 mm, f/1.75

- lens: US9182573B1/embodiment-10
- source: US9182573B1
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 1.75
- half_field_deg: 44.22
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 2.98 mm at f/1.75, with a half field of 44.22 degrees.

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
- Half field: 44.22 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.061 | 0.41 | 1.533 / 55.7 | element 1, stop, asphere |
| 2 | 6.375 | 0.22 | air | asphere |
| 3 | 2.241 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 4 | 1.677 | 0.15 | air | asphere |
| 5 | 9.642 | 0.82 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.834 | 0.34 | air | asphere |
| 7 | -0.635 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.794 | 0.03 | air | asphere |
| 9 | 1.539 | 0.88 | 1.544 / 55.9 | element 5, asphere |
| 10 | 1.124 | 0.39 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.166 | 1.3168E-01 | -1.1177E-01 | 1.2228E-01 | -2.3627E-01 | 3.0096E-01 | -1.8051E-01 | 0 |
| 2 | 40 | -1.1772E-01 | 5.9333E-02 | -8.9897E-02 | -4.1263E-02 | 5.687E-02 | -4.4115E-03 | -6.436E-02 |
| 3 | 3.4692 | -3.9426E-01 | 8.0504E-02 | 4.6706E-02 | -5.2815E-01 | 7.054E-01 | -4.1051E-01 | 0 |
| 4 | -0.11098 | -3.1994E-01 | 1.6061E-01 | -1.1711E-01 | 2.6465E-02 | -1.1824E-02 | 5.5165E-03 | 0 |
| 5 | -39.874 | -5.7376E-02 | -2.2069E-02 | 4.7207E-02 | -1.2741E-01 | 1.1338E-01 | -2.7995E-02 | 0 |
| 6 | 0.10409 | -1.3905E-01 | 1.2381E-01 | -2.3656E-01 | 3.1511E-01 | -2.0042E-01 | 4.9193E-02 | 0 |
| 7 | -2.7272 | -1.0679E-01 | 2.1673E-03 | 1.3252E-01 | -1.4342E-02 | -6.1498E-02 | 2.0604E-02 | 0 |
| 8 | -1.2439 | 2.3244E-01 | -2.0162E-01 | 1.0853E-01 | 3.7917E-02 | -5.8351E-02 | 1.5217E-02 | 0 |
| 9 | -12.243 | -7.0023E-02 | -7.5883E-02 | 7.9464E-02 | -4.8217E-02 | 1.6192E-02 | -2.4073E-03 | 0 |
| 10 | -5.7008 | -3.1799E-02 | -5.3885E-03 | 5.4144E-03 | -1.8049E-03 | 2.6917E-04 | -1.6033E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.524 | mm | 0.0442 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.914 | mm | 0.0953 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.962 | mm | 0.0237 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.862 | mm | 0.103 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -29.938 | mm | 0.24 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -30.2992): radii rounded to 3 decimals are too coarse
  for this weak element (-30.30 from the table against printed -29.938).
