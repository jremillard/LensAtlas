# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-3
- source: US7301712B2
- example: Example 3, in text.md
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
| 2 | -9.686 | 1.6384 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.6937 | 0.1018 | air | asphere |
| 4 | -5.1048 | 0.6 | 1.70514 / 41.2 | element 2, asphere |
| 5 | 0.8648 | 0.3762 | air | asphere |
| 6 | 6.5333 | 1.4299 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -1.4995 | 1 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.7389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -59.1814 | -0.1212 | 0.31625 | -0.97874 | 0.98482 |
| 3 | -3.19 | -0.098717 | 0.0025463 | -0.0026289 | 0.0074538 |
| 4 | 12.0804 | -0.024281 | -0.031148 | 0.022428 | 0.00062579 |
| 5 | -7.2129 | -0.067698 | 0.046894 | -0.019662 | 0.0017027 |
| 6 | 0 | -0.092594 | 0.069802 | -0.017483 | -0.00057216 |
| 7 | -2.7819 | -0.052887 | 0.0006656 | 0.0048128 | -0.0005775 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
