# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-4
- source: US7206143B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.7
- f_number: not given
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 4 elements and 6 aspheric surfaces. The focal length
is 4.7 mm, with a half field of 34 degrees.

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
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | 2.7742 | 0.8625 | 1.60311 / 60.64 | element 1 |
| 3 | -17.906 | 0.3632 | air |  |
| 4 | -3.9643 | 0.6 | 1.57268 / 33.51 | element 2, asphere |
| 5 | 4.2871 | 0.2022 | air | asphere |
| 6 | 22.7387 | 1.0168 | 1.50913 / 56.2 | element 3, asphere |
| 7 | -2.9109 | 0.2 | air | asphere |
| 8 | 1.8904 | 1 | 1.50913 / 56.2 | element 4, asphere |
| 9 | 1.5825 | 1.5109 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 8.1966 | -0.031174 | 0.062154 | -0.036541 | 0.016101 |
| 5 | -57.0316 | 0.05598 | -0.046238 | 0.012293 |  |
| 6 | 0 | 0.091922 | -0.050945 | 0.0096274 |  |
| 7 | -0.3738 | 0.025736 | 0.0035168 | -0.00056535 | 0.0003378 |
| 8 | -3.0464 | -0.031383 | -0.0010264 | 0.0014742 | -0.00012517 |
| 9 | -2.1898 | -0.045943 | 0.0084927 | -0.0010401 | 6.3153e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
