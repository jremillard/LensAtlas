# Miniature camera lens, 4 elements, 5.74 mm, f/4

- lens: US7035023B2/example-22
- source: US7035023B2
- example: Example 22, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.74
- f_number: 4
- half_field_deg: 30.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 4 elements
and 8 aspheric surfaces. The focal length is 5.74 mm at f/4, with a half field of 30.25 degrees.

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
- Half field: 30.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.17 | air | stop |
| 2 | 2.966 | 1.15 | 1.4918 / 56 | element 1, asphere |
| 3 | -1.983 | 0.52 | air | asphere |
| 4 | -0.789 | 0.7 | 1.5855 / 30.2 | element 2, asphere |
| 5 | -2.197 | 0.1 | air | asphere |
| 6 | 2.394 | 0.85 | 1.5247 / 56.2 | element 3, asphere |
| 7 | 37.71 | 0.89 | air | asphere |
| 8 | -2.305 | 1.8 | 1.5247 / 56.2 | element 4, asphere |
| 9 | -3.148 | 1.3 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.93518 | -2.28495E-02 | -3.64285E-02 | 4.775E-03 | -3.73734E-02 |
| 3 | -1.4849 | -8.46636E-02 | -1.70004E-02 | 1.47367E-02 | -1.34475E-02 |
| 4 | -2.09366 | -4.38542E-02 | 1.07912E-01 | -5.80549E-02 | 1.68042E-02 |
| 5 | -1.10606 | 5.81023E-02 | 2.73736E-02 | -8.1519E-03 | 1.70229E-03 |
| 6 | -12.3588 | -7.99009E-03 | -6.21774E-03 | 7.33792E-04 | -3.23767E-04 |
| 7 | 196.932 | 2.74421E-03 | -2.751E-04 | -4.64186E-04 | 4.92294E-05 |
| 8 | -0.537875 | -2.9656E-03 | 4.34754E-03 | 9.14878E-06 | -2.1523E-05 |
| 9 | -0.49589 | -2.78017E-03 | -2.21654E-04 | 8.12402E-05 | -1.44185E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.74 | mm | 0.023 | printed | lens table of Example 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
