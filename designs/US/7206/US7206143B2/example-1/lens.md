# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-1
- source: US7206143B2
- example: Example 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 3.0587 | 0.8585 | 1.60311 / 60.64 | element 1 |
| 3 | -10.6981 | 0.3951 | air |  |
| 4 | -3.1654 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 5.4377 | 0.2033 | air | asphere |
| 6 | -27.6495 | 1.0398 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.2615 | 0.2 | air | asphere |
| 8 | 1.7649 | 0.8 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.5213 | 1.5351 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.5182 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 4.2023 | -2.2305E-02 | 5.2369E-02 | -2.7263E-02 | 9.4663E-03 |
| 5 | -88.7312 | 2.2077E-02 | -1.9979E-02 | 4.0561E-03 | 0 |
| 6 | 268.9032 | 6.3212E-02 | -3.677E-02 | 8.5052E-03 | 0 |
| 7 | -1.1428 | 2.3346E-02 | -7.0393E-03 | 2.6723E-03 | 3.3657E-04 |
| 8 | -2.3742 | -2.8446E-02 | -2.2614E-03 | 1.2522E-03 | -8.3678E-05 |
| 9 | -2.3018 | -4.1581E-02 | 5.7947E-03 | -6.8801E-04 | 5.1911E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
