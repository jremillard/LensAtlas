# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-5-lens-table-19
- source: US7301712B2
- example: Example 5 lens table 19, in text.md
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
| 2 | -4.2723 | 0.9859 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.797 | 0.2057 | air | asphere |
| 4 | -20.161 | 0.6 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.9497 | 0.4803 | air | asphere |
| 6 | 4.6739 | 1.2757 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -2.3387 | 1 | air | asphere |
| 8 | infinity | 1 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 22.5176 | -0.187 | 0.28089 | -1.1438 | 0.92846 |
| 3 | -2.5781 | -0.15623 | -0.076367 | 0.093334 | -0.087816 |
| 4 | 0 | -0.0051907 | 0.00088894 | 0.017568 | -0.0036261 |
| 5 | -5.2062 | 0.0043573 | 0.011495 | -0.012427 | 0.0049772 |
| 6 | 0 | -0.044377 | 0.044915 | -0.016658 | 0.00087133 |
| 7 | -5.5015 | -0.026667 | 0.0051523 | 0.0058435 | -0.0021188 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 5 lens table 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
