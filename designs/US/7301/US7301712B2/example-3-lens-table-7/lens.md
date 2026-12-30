# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-3-lens-table-7
- source: US7301712B2
- example: Example 3 lens table 7, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.3
- f_number: not given
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.3 mm, with a half field of 36 degrees.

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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | air | stop |
| 2 | -11.15 | 1.7182 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.7398 | 0.1176 | air | asphere |
| 4 | -5.1048 | 0.6 | 1.70514 / 41.2 | element 2, asphere |
| 5 | 0.963 | 0.4287 | air | asphere |
| 6 | 52.7268 | 1.1705 | 1.65156 / 56.2 | element 3, asphere |
| 7 | -1.7038 | 1 | air | asphere |
| 8 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.5257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.08539 | 0.21454 | -0.67874 | 0.71918 |
| 3 | -3.2699 | -0.094083 | 0.021539 | -0.0047321 | 0.0061547 |
| 4 | 11.3618 | -0.025013 | -0.017135 | 0.024028 | -0.0025184 |
| 5 | -8.0182 | -0.064582 | 0.044917 | -0.018056 | 0.0015135 |
| 6 | 0 | -0.072737 | 0.067906 | -0.018897 | 0.00025877 |
| 7 | -2.9885 | -0.045662 | 0.00042454 | 0.0069167 | -0.0011382 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 3 lens table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
