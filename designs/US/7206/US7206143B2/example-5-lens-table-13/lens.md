# Miniature camera lens, 4 elements, 4.7 mm

- lens: US7206143B2/example-5-lens-table-13
- source: US7206143B2
- example: Example 5 lens table 13, in text.md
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
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 34 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.8466 | 0.7629 | 1.6516 / 58.55 | element 1 |
| 2 | -18.1171 | 0.1 | air |  |
| 3 | infinity | 0.4494 | air | stop |
| 4 | -4.3919 | 0.6 | 1.58423 / 30.4 | element 2, asphere |
| 5 | 12.6091 | 0.213 | air | asphere |
| 6 | -3.6435 | 0.8891 | 1.52542 / 55.7 | element 3, asphere |
| 7 | -1.8034 | 0.2 | air | asphere |
| 8 | 1.9373 | 0.8025 | 1.52542 / 55.7 | element 4, asphere |
| 9 | 1.6919 | 1.9536 | air | asphere |
| 10 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 11 | infinity | 0.3184 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 13.4593 | -0.011668 | -0.028971 | 0.017719 |
| 5 | 0 | 0.035029 | -0.037895 | -0.020912 |
| 6 | 0 | 0.15738 | -0.04564 | -0.016164 |
| 7 | -1.1579 | 0.010562 | 0.0097077 | 0.001116 |
| 8 | -5.0422 | -0.021966 | -0.008169 | 0.0011173 |
| 9 | -3.7633 | -0.037055 | 0.0012836 | -8.2364e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.7 | mm | 0.05 | printed | lens table of Example 5 lens table 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 3.17 mm.
