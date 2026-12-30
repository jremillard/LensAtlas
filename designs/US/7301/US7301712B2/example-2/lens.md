# Miniature camera lens, 3 elements, 3.3 mm

- lens: US7301712B2/example-2
- source: US7301712B2
- example: Example 2, in text.md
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
| 2 | -5.7501 | 1.5214 | 1.64 / 60.1 | element 1, asphere |
| 3 | -0.8591 | 0.1 | air | asphere |
| 4 | 9.57 | 0.6 | 1.71736 / 29.5 | element 2, asphere |
| 5 | 0.8679 | 0.6846 | air | asphere |
| 6 | 66.8603 | 1.2746 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -1.9604 | 0.2 | air | asphere |
| 8 | infinity | 2 | 1.51633 / 64.14 |  |
| 9 | infinity | 0.1502 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -81.2346 | -0.16822 | 0.25291 | -0.79239 | 0.72511 |
| 3 | -3.4464 | -0.11481 | 0.014273 | -0.0019287 | -0.0027564 |
| 4 | 0 | -0.032122 | -0.001409 | 0.0012145 | 0.0022021 |
| 5 | -5.3622 | 0.012231 | 0.0059299 | -0.013334 | 0.0047568 |
| 6 | 0 | -0.064796 | 0.07854 | -0.027986 | 0.0028273 |
| 7 | -2.5423 | -0.027889 | -0.0019066 | 0.0088761 | -0.0020576 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.3 | mm | 0.05 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
