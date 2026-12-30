# Miniature camera lens, 3 elements, 4.995 mm

- lens: US7532416B2/example-4
- source: US7532416B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.995
- half_field_deg: 33.611
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Panasonic Corporation from the patent "Imaging lens, imaging unit and
optical device". It has 3 elements and 6 aspheric surfaces. The focal length is 4.995 mm, with a
half field of 33.611 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 33.611 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | air |  |
| 2 | 5.13176 | 1.1858 | 1.60602 / 57.5 | element 1, asphere |
| 3 | -2.0626 | 0.6495 | air | asphere |
| 4 | -0.95563 | 0.9102 | 1.58387 / 30.9 | element 2, asphere |
| 5 | -4.58256 | 0.3929 | air | asphere |
| 6 | 2.19872 | 2.0549 | 1.53116 / 56.0 | element 3, asphere |
| 7 | 7.86594 | 0.3 | air | asphere |
| 8 | infinity | 0.43 | 1.51633 / 64.1 | filter or cover glass |
| 9 | infinity | 1.143687 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 25.8465 | -6.53643E-02 | -5.70615E-02 | 5.12728E-03 | -1.00546E-01 | 1.01476E-02 | 1.27524E-01 | -1.43226E-01 |
| 3 | 1.35899 | -2.8402E-02 | -1.37565E-02 | -8.67808E-03 | 1.46609E-02 | -2.02273E-03 | -6.68782E-03 | 2.46902E-03 |
| 4 | -0.859214 | 1.29496E-01 | -4.83813E-02 | -4.65824E-02 | 1.70338E-01 | -1.90674E-01 | 1.00189E-01 | -2.02053E-02 |
| 5 | 3.54447 | 1.75573E-02 | 1.51694E-02 | 1.01856E-02 | -6.75128E-03 | -2.34773E-04 | 9.13041E-04 | -1.71567E-04 |
| 6 | -7.61925 | -9.00511E-03 | 6.82672E-04 | 1.87463E-04 | -6.52365E-05 | 4.93797E-06 | -7.56999E-08 | -7.47629E-09 |
| 7 | 2.31319 | -1.59024E-02 | 1.73506E-03 | -5.04314E-04 | 5.83937E-05 | -3.22142E-06 | 1.2281E-07 | -7.2916E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.995 | mm | 0.02 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
