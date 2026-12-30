# Wide-angle lens, 13 elements, 24.55 mm, f/1.45

- lens: US7715117B2/example-1
- source: US7715117B2
- example: Numerical Example 1, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.55
- f_number: 1.45
- half_field_deg: 41.39
- wavelength_um: 0.5876
- reading: AI

## Description

A very fast wide-angle lens for single-lens reflex cameras by Canon from the patent "Optical system
and image pickup apparatus using the same". It has 13 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.88 | 2.994 | 1.83481 / 42.72 | element 1 |
| 2 | 27.026 | 8.344 | air |  |
| 3 | 71.747 | 3 | 1.58313 / 59.40 | element 2 |
| 4 | 25.706 | 6.931 | air | asphere |
| 5 | 92.706 | 4.947 | 1.88300 / 40.76 | element 3 |
| 6 | -127.713 | 0.697 | air |  |
| 7 | -97.467 | 2.5 | 1.49700 / 81.54 | element 4 |
| 8 | 39.023 | 5.825 | 1.83481 / 42.72 | element 5 |
| 9 | -1070.546 | 3.788 | air |  |
| 10 | 46.333 | 5.979 | 1.83481 / 42.72 | element 6 |
| 11 | -47.248 | 1.9 | 1.54814 / 45.79 | element 7 |
| 12 | 21.482 | 5.068 | air |  |
| 13 | -53.687 | 1.4 | 1.65412 / 39.70 | element 8 |
| 14 | 197.561 | 0.15 | air |  |
| 15 | 29.239 | 6.73 | 1.43387 / 95.10 | element 9 |
| 16 | -44.333 | 2.594 | air |  |
| 17 | infinity | 7.213 | air | stop |
| 18 | -17.904 | 3.777 | 1.60311 / 60.64 | element 10 |
| 19 | -15.383 | 2.15 | 1.80518 / 25.42 | element 11 |
| 20 | -48.206 | 0.25 | air |  |
| 21 | 97.922 | 8.536 | 1.61800 / 63.33 | element 12 |
| 22 | -29.308 | 0.25 | air |  |
| 23 | -162.434 | 5.284 | 1.80400 / 46.57 | element 13, asphere |
| 24 | -36.488 | 38.799 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -5.5766E-06 | -9.40593E-09 | 5.84551E-12 | -3.17028E-14 |
| 23 | 0 | -1.09975E-05 | -1.48146E-09 | -9.36205E-12 | -5.31145E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.55 | mm | 0.0982 | printed | lens table of Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field follows from the printed image height of 21.64 mm and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
