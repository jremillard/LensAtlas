# Camera lens, 4 elements, 1 mm

- lens: US7345830B2/example-2
- source: US7345830B2
- example: Example 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 1 mm.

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
| 1 | 0.409 | 0.23958 | 1.496999 / 80 | 2 in the patent, element 1 |
| 2 | 3.8957 | 0.14642 | air | 3 in the patent |
| 3 | -0.425 | 0.12883 | 1.602929 / 28 | 4 in the patent, element 2, asphere |
| 4 | -0.9853 | 0.01718 | air | 5 in the patent, asphere |
| 5 | 0.6749 | 0.18062 | 1.508692 / 56 | 6 in the patent, element 3, asphere |
| 6 | 0.668 | 0.06954 | air | 7 in the patent, asphere |
| 7 | 0.2611 | 0.15696 | 1.508692 / 56 | 8 in the patent, element 4, asphere |
| 8 | 0.2666 | 0.12024 | air | 9 in the patent, asphere |
| 9 | infinity | 0.06871 | 1.51633 / 64.1 | 10 in the patent |
| 10 | infinity | 0.12299 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 3 | 0.14 | -0.3205 | 2.248 | 26.6 | 120.3 | -1500 | -2812 | 48380 | -100000 |
| 4 | 3.831 | 1.106 | -19.41 | 114.1 | -106.8 | -757.7 | 259.4 | 9856 | -15020 |
| 5 | -5.349 | 0.6387 | -4.388 | 4.554 | 40.49 | -172.2 | -407.9 | 2329 | -2636 |
| 6 | -0.4655 | -1.976 | 3.103 | 4.213 | -16.17 | -10.48 | 79.66 | 566.5 | -818.8 |
| 7 | -4.98 | -1.286 | 5.246 | -18.92 | -14.98 | 44.78 | -45.9 | -13.39 | 249.1 |
| 8 | -3.156 | -1.527 | -1.031 | 15.96 | -39.99 | -44.42 | 99.26 | 207.6 | -314.2 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.5 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The K of the patent is 1 + K of this file: K = 1 means a sphere there, and rays come together only
  this way.
