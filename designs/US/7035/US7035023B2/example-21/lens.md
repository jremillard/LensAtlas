# Miniature camera lens, 4 elements, 4.479 mm, f/4

- lens: US7035023B2/example-21
- source: US7035023B2
- example: Example 21, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.479
- f_number: 4
- half_field_deg: 35.55
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 4 elements
and 7 aspheric surfaces. The focal length is 4.479 mm at f/4, with a half field of 35.55 degrees.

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
- Half field: 35.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.175 | 1.24 | 1.49171 / 57.4 | element 1, asphere |
| 3 | -1.755 | 0.39 | air | asphere |
| 4 | -0.725 | 0.7 | 1.58306 / 30.2 | element 2, asphere |
| 5 | -2.355 | 0.1 | air | asphere |
| 6 | 11.104 | 0.75 | 1.49171 / 57.4 | element 3, asphere |
| 7 | -12.331 | 0.1 | air | asphere |
| 8 | 2.281 | 1.05 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 2.944 | 1.67 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.212184 | -3.27859E-02 | -3.10002E-02 | -1.72472E-02 | -5.92294E-02 |
| 3 | -4.91103 | -2.12527E-01 | 5.30936E-03 | 6.77408E-02 | -7.62324E-02 |
| 4 | -1.68356 | -1.79957E-01 | 2.27703E-01 | -2.28509E-02 | -6.74392E-02 |
| 5 | 0.137952 | -2.75881E-02 | 1.07214E-01 | -3.34999E-02 | 7.19586E-03 |
| 6 | -68.3843 | -8.02638E-02 | -2.79767E-03 | 4.41503E-03 | -4.67332E-03 |
| 7 | 46.7356 | 2.44993E-02 | -1.65263E-02 | 3.35222E-03 | -3.7115E-04 |
| 8 | -13.2376 | 1.93488E-02 | -4.10484E-03 | 5.39604E-04 | -2.89967E-05 |
| 9 | -21.0096 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.479 | mm | 0.0179 | printed | lens table of Example 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
