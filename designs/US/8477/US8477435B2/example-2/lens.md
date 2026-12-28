# Miniature camera lens, 4 elements, 4.792 mm, f/2.8

- lens: US8477435B2/example-2
- source: US8477435B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.792
- f_number: 2.8
- half_field_deg: 30.94
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.792 mm at f/2.8, with a half field of 30.94 degrees.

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
- Half field: 30.94 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.412 | 0.8547 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -7.212 | 0.05 | air | asphere |
| 4 | 17.513 | 0.3629 | 1.6142 / 26 | element 2, asphere |
| 5 | 1.677 | 0.3525 | air | asphere |
| 6 | -3.289 | 0.5835 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -3.326 | 0.1084 | air | asphere |
| 8 | 232.737 | 1.3942 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -45.863 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.0252 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.7131351 | -3.329571E-02 | -3.025131E-02 | 6.952348E-02 | -9.09533E-02 | 0 | 0 | 0 |
| 3 | 70.04994 | 2.254029E-03 | 3.700801E-01 | -3.337891E-01 | -7.588148E-02 | 0 | 0 | 0 |
| 4 | 0 | -8.123492E-02 | 2.096769E-01 | 1.582786E-01 | -6.600632E-01 | 0 | 0 | 0 |
| 5 | -0.9407782 | -6.5438E-02 | 3.124348E-01 | -1.7475E-01 | -3.055272E-02 | 0 | 0 | 0 |
| 6 | 0 | -7.554145E-03 | 1.039733E-01 | -5.65882E-03 | -2.544293E-02 | -4.041081E-02 | -1.234665E-02 | 5.290247E-02 |
| 7 | -2.843598 | 4.95093E-02 | 3.078206E-02 | -3.762001E-03 | -4.647388E-03 | -1.649726E-03 | -1.839471E-04 | 2.508097E-04 |
| 8 | 0 | -2.010199E-02 | 4.65841E-03 | -2.335303E-03 | 6.661889E-04 | 5.253883E-04 | 5.670708E-05 | -1.032293E-04 |
| 9 | -1000 | -1.804855E-02 | -1.196299E-02 | 3.829191E-03 | -5.848147E-04 | -5.434352E-05 | 1.414815E-05 | -3.21505E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.792 | mm | 0.0192 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
