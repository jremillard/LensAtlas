# Zoom lens for a 35 mm camera, 8 elements, 36.21 to 68.3 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-10
- source: US4726666A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.21 to 68.3
- f_number: 3.6 to 4.6
- half_field_deg: 32 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A standard zoom lens for a 35 mm camera with two groups, a negative one in front and a positive one
behind. The last lens is thin and has two aspheric faces. 8 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d16 |
|---|---|---|---|---|---|
| 1 | 36.21 | 3.6 | 32 | 32 | 37.64 |
| 2 | 49.88 | not given | not given | 13.8 | 45.41 |
| 3 | 68.3 | 4.6 | 17.5 | 0.8 | 55.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.436 | 1.4 | 1.72000 / 43.7 | element 1 |
| 2 | 27.458 | 2.4 | air |  |
| 3 | 41.297 | 1.4 | 1.77250 / 49.6 | element 2 |
| 4 | 28.486 | 5 | air |  |
| 5 | 28.107 | 3.8 | 1.78470 / 26.2 | element 3 |
| 6 | 44.853 | d6 | air |  |
| 7 | 21.42 | 4 | 1.60311 / 60.7 | element 4 |
| 8 | 271.015 | 2.6 | air |  |
| 9 | 18.748 | 3.6 | 1.60311 / 60.7 | element 5 |
| 10 | 52.026 | 0.7 | air |  |
| 11 | 200.265 | 5.5 | 1.80518 / 25.4 | element 6 |
| 12 | 15.626 | 2.8 | air |  |
| 13 | -25.19 | 1.5 | 1.77250 / 49.6 | element 7 |
| 14 | -27.423 | 0.5 | air |  |
| 15 | 25.729 | 2 | 1.67270 / 32.1 | element 8, asphere |
| 16 | 84.088 | d16 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 15 | -2.70009 | -6.89073E-07 | -7.56256E-07 | -1.64291E-07 | -2.92319E-08 | -4.19946E-09 | -4.89686E-10 | -4.41276E-11 | -2.14513E-12 | 2.53048E-13 |
| 16 | 0.647182 | 1.10009E-05 | 3.10228E-08 | -1.88608E-07 | -3.49242E-08 | -4.39969E-09 | -4.18323E-10 | -3.0436E-11 | -7.3442E-13 | 3.1459E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.21 | mm | 0.1448 | printed | table of embodiment 10 in text.md |
| f_2 | focal length | position 2 | 49.88 | mm | 0.1995 | printed | table of embodiment 10 in text.md |
| f_3 | focal length | position 3 | 68.3 | mm | 0.2732 | printed | table of embodiment 10 in text.md |
| bf_1 | back focal distance | position 1 | 37.64 | mm | 0.113 | printed | table of embodiment 10 in text.md |
| bf_2 | back focal distance | position 2 | 45.41 | mm | 0.136 | printed | table of embodiment 10 in text.md |
| bf_3 | back focal distance | position 3 | 55.89 | mm | 0.168 | printed | table of embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -65.03 and 36.98 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
