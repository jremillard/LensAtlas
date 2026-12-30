# Miniature camera lens, 3 elements, 3.73 mm

- lens: US7301712B2/example-1-lens-table-11
- source: US7301712B2
- example: Example 1 lens table 11, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: not given
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Image-formation optical system, and
imaging system incorporating the same". It has 3 elements and 6 aspheric surfaces. The focal length
is 3.73 mm, with a half field of 32.7 degrees.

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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1696 | air | stop |
| 2 | -11.0541 | 1.1212 | 1.52542 / 55.78 | element 1, asphere |
| 3 | -0.8354 | 0.1144 | air | asphere |
| 4 | -20.1658 | 0.6782 | 1.58423 / 30.49 | element 2, asphere |
| 5 | 0.8891 | 0.5892 | air | asphere |
| 6 | 3.2644 | 1.1603 | 1.52542 / 55.78 | element 3, asphere |
| 7 | -4.4171 | 0.3 | air | asphere |
| 8 | infinity | 2 | 1.51633 / 64.1 |  |
| 9 | infinity | 0.2469 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 20.6298 | -0.14605 | 0.081598 | -0.41554 | 0.26589 |
| 3 | -3.0962 | -0.14289 | -0.014452 | 0.035563 | -0.033357 |
| 4 | 0 | -0.0038125 | 0.017604 | 0.020635 | -0.012278 |
| 5 | -4.8586 | 0.0047243 | 0.014633 | 0.0057255 | -0.0044597 |
| 6 | 0 | -0.050546 | 0.021779 | -0.0060043 | 0.0003638 |
| 7 | -27.4772 | -0.01773 | 0.0051424 | -0.00025695 | -0.00041667 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | lens table of Example 1 lens table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Image height in the patent: 2.4 mm.
