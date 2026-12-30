# Miniature camera lens, 3 elements, 4.501 mm, f/4

- lens: US7035023B2/example-14
- source: US7035023B2
- example: Example 14, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.501
- f_number: 4
- half_field_deg: 35.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 4.501 mm at f/4, with a half field of 35.4 degrees.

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
- Half field: 35.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 1.985 | 1.25 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -1.609 | 0.23 | air | asphere |
| 4 | -0.867 | 1 | 1.81474 / 37 | element 2, asphere |
| 5 | -5.485 | 0.48 | air | asphere |
| 6 | 1.496 | 1.4 | 1.49171 / 57.4 | element 3, asphere |
| 7 | 3.07 | 1.54 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 4.58907 | -8.9297E-02 | -1.37341E-01 | 1.38807E-01 | -5.34763E-01 |
| 3 | -4.01601 | -2.57713E-01 | 1.54343E-01 | -3.3349E-01 | 2.03944E-01 |
| 4 | -3.50642 | -5.56975E-01 | 9.43454E-01 | -1.28937E+00 | 7.48294E-01 |
| 5 | -1.92013 | -6.66755E-02 | 1.29249E-01 | -6.04606E-02 | 1.21338E-02 |
| 6 | -4.99574 | -1.90402E-02 | 3.99856E-03 | -3.29057E-05 | -6.85647E-05 |
| 7 | -0.78917 | -3.2342E-02 | -1.93826E-03 | 1.12646E-03 | -1.16186E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.501 | mm | 0.018 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
