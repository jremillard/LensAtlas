# Zoom lens for a 35 mm camera, 8 elements, 36.22 to 68.3 mm, f/3.6 to 4.6

- lens: US4726666A/embodiment-13
- source: US4726666A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.22 to 68.3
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
| 1 | 36.22 | 3.6 | 32 | 30 | 38.86 |
| 2 | 49.63 | not given | not given | 13.2 | 46.81 |
| 3 | 68.3 | 4.6 | 17.5 | 0.8 | 57.86 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.572 | 1.4 | 1.72000 / 43.7 | element 1 |
| 2 | 25.981 | 2.4 | air |  |
| 3 | 45.021 | 1.4 | 1.77250 / 49.6 | element 2 |
| 4 | 30.015 | 5 | air |  |
| 5 | 28.568 | 3.2 | 1.78470 / 26.2 | element 3 |
| 6 | 48.386 | d6 | air |  |
| 7 | 19.592 | 4 | 1.60311 / 60.7 | element 4 |
| 8 | 213.689 | 2.6 | air |  |
| 9 | 19.245 | 3.6 | 1.60311 / 60.7 | element 5 |
| 10 | 53.724 | 0.7 | air |  |
| 11 | 492.523 | 4.5 | 1.80518 / 25.4 | element 6 |
| 12 | 16.307 | 2.8 | air |  |
| 13 | -26.218 | 1.5 | 1.77250 / 49.6 | element 7, asphere |
| 14 | -29.215 | 0.2 | air | asphere |
| 15 | 26.166 | 2 | 1.67270 / 32.1 | element 8 |
| 16 | 90.185 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 13 | -7.54546 | 1.77893E-07 | -2.09121E-07 | 5.36071E-08 | 2.19981E-08 | 4.45507E-09 | 6.63674E-10 | 7.76937E-11 | 6.54205E-12 | 1.21333E-13 |
| 14 | -14.333 | 4.53363E-06 | 1.8303E-06 | 2.67232E-07 | 2.97545E-08 | 2.85368E-09 | 2.82284E-10 | 3.89524E-11 | 7.66816E-12 | 1.64786E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.22 | mm | 0.1449 | printed | table of embodiment 13 in text.md |
| f_2 | focal length | position 2 | 49.63 | mm | 0.1985 | printed | table of embodiment 13 in text.md |
| f_3 | focal length | position 3 | 68.3 | mm | 0.2732 | printed | table of embodiment 13 in text.md |
| bf_1 | back focal distance | position 1 | 38.86 | mm | 0.117 | printed | table of embodiment 13 in text.md |
| bf_2 | back focal distance | position 2 | 46.81 | mm | 0.14 | printed | table of embodiment 13 in text.md |
| bf_3 | back focal distance | position 3 | 57.86 | mm | 0.174 | printed | table of embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints "A = -1.43330E-01" for the conic constant of surface 14. It is K = -14.333: with
  it the lens is sharp at both ends, and the printed difference between both aspheres and their
  spheres follows (-0.038 mm). With -0.14333 the outer rays miss the focus by more than 1 mm.
- The aspheric terms have the exponents 4 to 12, odd ones among them, as printed.
- The printed focal lengths of the two groups, -61.66 and 36.51 mm, follow from the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
