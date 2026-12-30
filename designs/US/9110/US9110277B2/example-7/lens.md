# Projection zoom lens, 11 elements, 15.83 to 25.4 mm, f/1.56 to 1.99

- lens: US9110277B2/example-7
- source: US9110277B2
- example: Example 7, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.83 to 25.4
- f_number: 1.56 to 1.99
- half_field_deg: 31.1 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Seiko Epson from the patent "Projection zoom lens". It has 11 elements
with 4 aspheric surfaces. The focal length is 15.83 to 25.4 mm at f/1.56 to 1.99, with a half field
of 31.1 to 20.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d10 | d13 | d20 | object distance |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 15.83 | 1.56 | 31.1 | 5.45 | 21.58 | 11.7 | 1.97 | 1.1 | 1700 |
| 2 | 20.53 | 1.77 | 25.1 | 7.38 | 7.66 | 11.42 | 2.87 | 12.03 | 2200 |
| 3 | 25.4 | 1.99 | 20.9 | 4.8 | 1 | 10.65 | 4 | 20.7 | 2700 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.275 | 2 | 1.65844 / 50.9 |  |
| 2 | 23.14 | d2 | air |  |
| 3 | 36.69 | 3 | 1.53116 / 56.0 | asphere |
| 4 | 22.058 | 17.17 | air | asphere |
| 5 | -25.566 | 2 | 1.6968 / 55.5 |  |
| 6 | -42.483 | 0.1 | air |  |
| 7 | 185.266 | 3.5 | 1.60737 / 27.0 |  |
| 8 | -98.247 | d8 | air | asphere |
| 9 | 28.585 | 5 | 1.65844 / 50.9 |  |
| 10 | -376.982 | d10 | air |  |
| 11 | infinity | 0 | air | stop |
| 12 | 27.92 | 3.8 | 1.72342 / 38.0 |  |
| 13 | 111.207 | d13 | air |  |
| 14 | -72.062 | 1.5 | 1.80518 / 25.4 |  |
| 15 | 36.401 | 3.58 | air |  |
| 16 | -17.819 | 2 | 1.64769 / 33.8 |  |
| 17 | 24.528 | 4.8 | 1.58642 / 60.8 |  |
| 18 | -78.564 | 0.1 | air | asphere |
| 19 | 83.865 | 6.4 | 1.58913 / 61.1 |  |
| 20 | -20.946 | d20 | air |  |
| 21 | 37.168 | 5.2 | 1.51633 / 64.1 |  |
| 22 | -135.89 | 5.75 | air |  |
| 23 | infinity | 25.75 | 1.51633 / 64.1 | plane plate |
| 24 | infinity | 3 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 2.3379 | -1.1365E-06 | 0 | 0 | 0 | 0 |
| 4 | 0 | -1.6397E-05 | -1.4618E-08 | 2.6093E-12 | -3.63E-14 | -2.91E-17 |
| 8 | -5.6842 | 2.4757E-06 | 1.2638E-09 | 1.4347E-11 | 0 | 0 |
| 18 | 0 | 2.9735E-05 | 1.4967E-08 | 4.2471E-11 | -6.3983E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.83 | mm | 0.317 | printed | Tables 25 to 28 |
| f_2 | focal length | position 2 | 20.53 | mm | 0.411 | printed | Tables 25 to 28 |
| f_3 | focal length | position 3 | 25.4 | mm | 0.508 | printed | Tables 25 to 28 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The calculated focal lengths are about 0.2 mm (1 to 2 %) shorter than printed at every position,
  in all seven examples. At the printed screen distance the image lies within 0.1 mm of the printed
  place and is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
