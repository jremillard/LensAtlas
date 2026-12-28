# Miniature camera lens, 4 elements, 4.787 mm, f/2.8

- lens: US8842378B2/example-6
- source: US8842378B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.787
- f_number: 2.8
- half_field_deg: 30.96
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 4.787 mm at f/2.8, with a half field of 30.96 degrees.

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
- Half field: 30.96 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.717 | 0.5855 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.143 | 0.05 | air | asphere |
| 4 | 101.561 | 0.28 | 1.585 / 29 | element 2 |
| 5 | 2.965 | 1.1446 | air |  |
| 6 | -1.358 | 0.5804 | 1.585 / 29 | element 3, asphere |
| 7 | -1.606 | 0.05 | air | asphere |
| 8 | 1.721 | 0.6703 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.452 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.977 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2845553 | -4.949311E-03 | -8.999397E-02 | 1.403312E-01 | -1.330315E-01 | 0 | 0 | 0 |
| 3 | -102.4526 | -2.359451E-02 | -4.99223E-02 | 6.457818E-02 | -8.417329E-02 | 0 | 0 | 0 |
| 6 | -6.880553 | -1.547665E-01 | 7.877087E-02 | -4.928846E-02 | -1.142651E-01 | 2.340331E-02 | 8.391176E-02 | -5.957121E-02 |
| 7 | -0.2013437 | 4.677112E-02 | 1.96259E-02 | -2.873583E-02 | 3.892953E-03 | 2.578774E-03 | 2.30593E-05 | 4.291869E-06 |
| 8 | -1.019482 | -1.60947E-01 | 3.703774E-02 | -5.941197E-04 | -1.121737E-03 | 1.887399E-05 | 4.291904E-05 | -4.626061E-06 |
| 9 | -2.352517 | -1.314209E-01 | 3.462338E-02 | -3.618695E-03 | -3.019371E-04 | 6.447691E-05 | 5.153162E-06 | -1.152407E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.787 | mm | 0.0191 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
