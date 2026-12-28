# Miniature camera lens, 5 elements, 4.295 mm, f/2.45

- lens: US8917457B2/example-1
- source: US8917457B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.295
- f_number: 2.45
- half_field_deg: 34.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens,
imaging optical device, and digital equipment". It has 5 elements and 10 aspheric surfaces. The
focal length is 4.295 mm at f/2.45, with a half field of 34.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.454 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.512 | 0.532 | 1.5447 / 56.15 | element 1, asphere |
| 2 | -96.043 | 0.14 | air | asphere |
| 3 | infinity | -0.033 | air | stop |
| 4 | 3.548 | 0.1 | 1.632 / 23.41 | element 2, asphere |
| 5 | 1.563 | 0.95 | air | asphere |
| 6 | 2.2 | 0.2 | 1.5447 / 56.15 | element 3, asphere |
| 7 | 1.88 | 0.229 | air | asphere |
| 8 | -16.896 | 0.689 | 1.54577 / 44.11 | element 4, asphere |
| 9 | -2.043 | 0.667 | air | asphere |
| 10 | 4.902 | 0.35 | 1.53048 / 55.72 | element 5, asphere |
| 11 | 1.374 | 0.512 | air | asphere |
| 12 | infinity | 0.145 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.093784 | -6.5748E-03 | 1.0845E-02 | -1.9588E-02 | 1.1876E-02 | 0 | 0 | 0 |
| 2 | -50 | 6.7283E-02 | -6.4351E-02 | 5.07E-02 | -1.5895E-02 | 0 | 0 | 0 |
| 4 | -4.3891 | 1.629E-02 | 2.546E-02 | -1.7945E-02 | 6.0302E-03 | -7.8364E-03 | 0 | 0 |
| 5 | -3.176 | 5.9008E-02 | 9.6928E-02 | -4.8324E-02 | -3.3744E-02 | 6.7187E-02 | 0 | 0 |
| 6 | -7.7945 | -6.6004E-02 | -6.9701E-03 | -5.303E-04 | -2.191E-03 | -1.0291E-04 | 0 | 0 |
| 7 | -6.0247 | -4.0797E-02 | -6.7097E-03 | 9.1789E-04 | 4.2384E-04 | -3.2256E-04 | 0 | 0 |
| 8 | -1086.4 | -1.0293E-02 | 8.1179E-03 | 2.6376E-03 | -8.4786E-04 | -4.794E-05 | 0 | 0 |
| 9 | -8.0551 | -8.1475E-02 | 5.5778E-02 | -3.2822E-02 | 1.6883E-02 | -3.4128E-03 | -3.8362E-05 | 5.4534E-05 |
| 10 | -234.65 | -1.8893E-01 | 6.8964E-02 | -9.2218E-03 | -3.4737E-04 | 1.2536E-04 | 1.5752E-06 | 0 |
| 11 | -8.8817 | -8.8437E-02 | 2.7893E-02 | -7.0892E-03 | 1.2512E-03 | -1.4933E-04 | 8.3337E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.295 | mm | 0.0172 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.904 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.454 deg | 3.006 | mm | 0.0601 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
