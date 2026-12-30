# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-7
- source: US7206143B2
- example: Example 7, in text.md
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
| 2 | 5.2266 | 1.2201 | 1.6779 / 50.72 | element 1, asphere |
| 3 | -1.8052 | 0.2 | air |  |
| 4 | -1.4786 | 0.6 | 1.6727 / 32.1 | element 2, asphere |
| 5 | 33.7345 | 0.2093 | air |  |
| 6 | 86.4611 | 0.85 | 1.62299 / 58.16 | element 3, asphere |
| 7 | -5.1116 | 0.4982 | air | asphere |
| 8 | 2.2029 | 0.8724 | 1.63854 / 55.38 | element 4, asphere |
| 9 | 1.9068 | 1.5 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -8.0552 | -0.022916 | -0.012521 | -0.01494 |  |
| 4 | 0 | 0.06632 | 0.020831 | 0.0093086 |  |
| 6 | 0 | 0.028798 | -0.0032131 | -0.0019396 |  |
| 7 | 1.991 | -0.0010405 | 0.026707 | -0.005066 |  |
| 8 | -6.0203 | -0.033787 | -0.0040427 | 0.0029 | -0.00033624 |
| 9 | -3.411 | -0.042925 | 0.0053809 | -0.0002953 |  |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
