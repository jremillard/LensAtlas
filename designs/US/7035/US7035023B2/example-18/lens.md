# Miniature camera lens, 3 elements, 4.1 mm, f/4

- lens: US7035023B2/example-18
- source: US7035023B2
- example: Example 18, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 4
- half_field_deg: 30.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 3 elements
and 5 aspheric surfaces. The focal length is 4.1 mm at f/4, with a half field of 30.85 degrees.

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
- Half field: 30.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.18 | air | stop |
| 2 | 2.284 | 1.4 | 1.58913 / 61.3 | element 1, asphere |
| 3 | -1.379 | 0.27 | air | asphere |
| 4 | -0.652 | 0.8 | 1.81474 / 37 | element 2, asphere |
| 5 | -2.937 | 0.2 | air | asphere |
| 6 | 1.472 | 1.25 | 1.58913 / 61.3 | element 3, asphere |
| 7 | 5.97 | 1.89 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 6.53519 | -8.75681E-02 | -1.09551E-01 | 6.04964E-02 | -3.45418E-01 |
| 3 | -11.0076 | -4.48064E-01 | 5.77645E-01 | -6.63715E-01 | 2.92539E-01 |
| 4 | -3.25374 | -4.99765E-01 | 1.04344E+00 | -1.24046E+00 | 5.78701E-01 |
| 5 | -2.38572 | -1.00182E-02 | 1.15899E-01 | -6.42586E-02 | 1.35901E-02 |
| 6 | -7.76116 | 5.84699E-03 | 5.80957E-04 | -2.15246E-04 | 2.48015E-05 |
| 7 | -40.997 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
