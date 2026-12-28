# Miniature camera lens, 6 elements, 4.3 mm, f/2.2

- lens: US9448387B2/example-7
- source: US9448387B2
- example: Example 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.3
- f_number: 2.2
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.3 mm at f/2.2, with a half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.481 | 0.517 | 1.5346 / 56.1 | element 1, asphere |
| 2 | -5.004 | 0.131 | air | stop, asphere |
| 3 | -9.022 | 0.717 | 1.5346 / 56.1 | element 2, asphere |
| 4 | -1.978 | 0.039 | air | asphere |
| 5 | -5.567 | 0.281 | 1.6355 / 24 | element 3, asphere |
| 6 | 4.042 | 0.577 | air | asphere |
| 7 | -2.352 | 0.6 | 1.6142 / 26 | element 4, asphere |
| 8 | -1.897 | 0.092 | air | asphere |
| 9 | 2.617 | 0.705 | 1.5346 / 56.1 | element 5, asphere |
| 10 | 2.62 | 0.458 | air | asphere |
| 11 | -12.894 | 0.381 | 1.5346 / 56.1 | element 6, asphere |
| 12 | 3.288 | 0.1 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.649 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -5.529E-02 | -1.943E-03 | -4.003E-02 | 2.322E-02 | 1.073E-02 | -2.193E-02 | 9.475E-03 |
| 2 | 0 | -2.363E-02 | 2.586E-03 | -2.887E-02 | 1.906E-02 | 2.767E-02 | -5.102E-02 | 2.631E-02 |
| 3 | 0 | 3.794E-02 | -2.509E-02 | 2.2E-02 | -5.348E-02 | 2.091E-02 | -5.594E-03 | 3.944E-03 |
| 4 | 0 | -1.782E-02 | -2.103E-02 | 2.501E-03 | 2.279E-04 | -1.102E-03 | 8.723E-04 | -7.985E-04 |
| 5 | 0 | -1.498E-01 | 4.669E-02 | 2.39E-02 | -7.375E-04 | 1.289E-02 | -1.463E-02 | 3.616E-03 |
| 6 | 0 | -9.326E-02 | 3.885E-02 | -1.429E-04 | 1.505E-03 | -7.099E-03 | 6.277E-03 | -2.019E-03 |
| 7 | 0 | 1.374E-01 | -1.221E-01 | 8.381E-02 | -5.938E-02 | 9.481E-03 | 5.872E-03 | -1.715E-03 |
| 8 | 0 | 3.155E-02 | 1.808E-02 | -1.385E-02 | 1.194E-03 | -1.112E-03 | 2.761E-04 | 2.848E-04 |
| 9 | 0 | -1.57E-01 | 5.478E-02 | -2.065E-02 | 2.264E-03 | -2.503E-04 | 1.755E-04 | -2.848E-05 |
| 10 | 0 | -1.209E-01 | 2.828E-02 | -8.362E-03 | 9.025E-04 | 2.104E-04 | -5.16E-05 | 2.613E-06 |
| 11 | 0 | -8.595E-02 | 1.544E-02 | 2.164E-04 | 2.321E-05 | -5.827E-05 | 6.477E-06 | -1.623E-07 |
| 12 | 0 | -9.589E-02 | 2.497E-02 | -3.648E-03 | 1.962E-04 | 8.815E-06 | -1.715E-06 | 6.812E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
