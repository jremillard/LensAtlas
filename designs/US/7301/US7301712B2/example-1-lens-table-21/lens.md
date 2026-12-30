# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-1-lens-table-21
- source: US7301712B2
- example: Example 1 lens table 21, in text.md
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
| 1 | infinity | 0.12 | air | stop |
| 2 | -2.6726 | 0.9687 | 1.49241 / 57.66 | element 1, asphere |
| 3 | -0.9138 | 0.1 | air | asphere |
| 4 | 2.8532 | 0.8 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.9461 | 0.68 | air | asphere |
| 6 | 3.3561 | 1.2969 | 1.49241 / 57.66 | element 3, asphere |
| 7 | -5.5439 | 0.5 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.1749 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -0.12923 | -0.026271 | -0.076282 |  |
| 3 | -2.6868 | -0.15367 | 0.050013 | -0.045494 |  |
| 4 | -18.33 | 0.08048 | -0.008995 | 0.00078434 |  |
| 5 | -4.2745 | 0.027143 | 0.014933 | 0.00013242 |  |
| 6 | -34.8663 | 0.032814 | -0.044307 | 0.023091 | -0.0059202 |
| 7 | 7.2292 | 0.013056 | 0.0023976 | -0.0012672 | -8.5404e-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 1 lens table 21 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
