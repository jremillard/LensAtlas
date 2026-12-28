# Miniature camera lens, 4 elements, 6.78 mm, f/1.8

- lens: US10295799B2/example-4
- source: US10295799B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.78
- f_number: 1.8
- half_field_deg: 25.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NANCHANG O-FILM OPTICAL-ELECTRONIC TECH CO., LTD. from the patent
"Imaging lens and imaging apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is
6.78 mm at f/1.8, with a half field of 25.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.288 | 2.6 | 1.90366 / 31.31 | element 1 |
| 2 | infinity | 0.45 | air |  |
| 3 | -4.8799 | 0.83 | 1.6336 / 23.61 | element 2, asphere |
| 4 | 4.2783 | 0.3 | air | asphere |
| 5 | infinity | 0.7 | air | stop |
| 6 | -8.5 | 1.8127 | 1.53114 / 55.44 | element 3, asphere |
| 7 | -6.2631 | 0.1 | air | asphere |
| 8 | 2.9096 | 1.2114 | 1.53114 / 55.44 | element 4, asphere |
| 9 | -32.612 | 2.4 | air | asphere |
| 10 | infinity | 1 | 1.5168 / 64.2 |  |
| 11 | infinity | 2.3369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 2.2741981E-03 | 1.3529127E-03 | 1.8968717E-03 | -2.9727994E-04 | -8.6087094E-05 | -1.1924552E-05 | 0 |
| 4 | -1 | 2.6606304E-02 | -7.2569772E-02 | 1.1887319E-01 | -1.1252237E-01 | 5.7943644E-02 | -1.2590385E-02 | 0 |
| 6 | -1 | -3.0179864E-03 | 3.3417701E-02 | -1.2701962E-01 | 1.3576726E-01 | -6.6294702E-02 | 8.168947E-03 | 4.4178354E-04 |
| 7 | -1 | -1.013514E-01 | 3.4954952E-02 | -2.1418564E-02 | 2.27019E-02 | -1.4245146E-02 | 3.1177004E-03 | 1.8329509E-05 |
| 8 | 0.1600226 | -8.955128E-02 | 4.4378129E-04 | 2.9572726E-02 | -1.775783E-02 | 2.3549737E-03 | 2.9073776E-04 | 5.2295361E-05 |
| 9 | 0 | 0 | -3.7473811E-03 | -1.6376081E-03 | 8.4881609E-05 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 5.913999E-04 | 2.623024E-04 | 3.1570659E-06 | -3.7577069E-05 | -1.1006883E-05 | -3.1368581E-05 | 1.6472401E-05 |
| 7 | 9.2408016E-06 | -9.5310594E-06 | -1.0313521E-05 | -1.4400728E-06 | -1.2707981E-06 | 1.2661399E-07 | -1.1979228E-08 |
| 8 | -1.659799E-06 | -1.814895E-05 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 6 | -1.9494613E-05 | 3.3024902E-06 | 3.8789834E-06 | -1.6481849E-06 |
| 7 | 2.9959221E-07 | 2.0489221E-08 | -1.6193511E-08 | -6.3189583E-09 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.78 | mm | 0.0271 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Surface 3 A8 is printed -1.924552E-05; read as -1.1924552E-05, as in the other examples with the
  same surface.
