# Miniature camera lens, 3 elements, 1.59 mm, f/2.4

- lens: US8792186B2/example-5
- source: US8792186B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.59
- f_number: 2.4
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens and imaging device". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.59 mm at f/2.4, with a half field of
38.9 degrees.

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
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.02 | 0.321 | 1.497 / 81.6 | element 1, stop, asphere |
| 2 | -107.5 | 0.383 | air | asphere |
| 3 | -0.99 | 0.281 | 1.497 / 81.6 | element 2, asphere |
| 4 | -0.877 | 0.027 | air | asphere |
| 5 | 0.674 | 0.316 | 1.5351 / 56.1 | element 3, asphere |
| 6 | 0.568 | 0.27 | air | asphere |
| 7 | infinity | 0.21 | 1.5163 / 64.1 |  |
| 8 | infinity | 0.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.514 | 7.406E-02 | 1.782E+00 | -2.51E+01 | 6.532E+01 | 2.379E+01 | -1.163E+02 | 0 |
| 2 | 10 | -6.251E-02 | -4.449E+00 | 1.323E+01 | -2.339E+01 | -3.895E+00 | -2.019E+02 | 0 |
| 3 | -19.65 | -6.09E-02 | 5.172E+00 | -9.352E+01 | 5.022E+02 | -1.42E+03 | 2.586E+03 | -2.458E+03 |
| 4 | 0.8398 | 1.434E+00 | -3.704E+00 | 9.132E-01 | 1.35E+01 | 1.382E+01 | 2.136E+01 | -1.017E+01 |
| 5 | -2.984 | -8.335E-01 | -7.978E-01 | 2.134E-01 | 2.016E+00 | -3.519E-01 | -9.361E-01 | 7.83E-01 |
| 6 | -2.147 | -1.03E+00 | 9.282E-01 | -5.74E-01 | -7.834E-03 | -9.665E-02 | 4.986E-01 | -3.503E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.59 | mm | 0.00636 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
