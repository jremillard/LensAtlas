# Zoom lens, 13 elements, 39.1 to 145.5 mm, f/3.6 to 8

- lens: US5640276A/example-3
- source: US5640276A
- example: Example 3 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 145.5
- f_number: 3.6 to 8
- half_field_deg: 28.92 to 8.445
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Four-unit zoom lens system having a high
zoom ratio". It has 13 elements and 3 aspheric surfaces. The focal length is 39.1 to 145.5 mm at
f/3.6 to 8, with a half field of 28.92 to 8.445 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d18 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 3.6 | 28.92 | 5 | 15.856 | 2.284 | 7 |
| 2 | 75.5 | 5.4 | 15.965 | 22.9 | 6.813 | 8.909 | 22.3 |
| 3 | 145.5 | 8 | 8.445 | 26.726 | 1.5 | 10.111 | 65.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.715 | 2 | 1.84666 / 23.78 | element 1 |
| 2 | 31.765 | 0.92 | air |  |
| 3 | 27.271 | 5 | 1.51454 / 54.69 | element 2 |
| 4 | 270.861 | d4 | air |  |
| 5 | -30.087 | 1.3 | 1.883 / 40.78 | element 3 |
| 6 | 18.532 | 1.69 | air |  |
| 7 | 33.819 | 3.5 | 1.84666 / 23.78 | element 4 |
| 8 | -59.01 | 1.45 | air |  |
| 9 | -27.1 | 1.2 | 1.72916 / 54.68 | element 5 |
| 10 | -35.02 | 2.12 | air |  |
| 11 | infinity | 1.7 | air | stop |
| 12 | 78.901 | 3 | 1.56732 / 42.83 | element 6 |
| 13 | -54.294 | 0.2 | air |  |
| 14 | 33.537 | 3 | 1.56732 / 42.83 | element 7 |
| 15 | -71.253 | 0.65 | air |  |
| 16 | 481.571 | 1.5 | 1.80518 / 25.43 | element 8 |
| 17 | 16.31 | 6 | 1.51633 / 64.15 | element 9 |
| 18 | -21.356 | d18 | air | asphere |
| 19 | -45.354 | 3.5 | 1.76182 / 26.52 | element 10 |
| 20 | -25.294 | 2.05 | air |  |
| 21 | -30.857 | 1.8 | 1.804 / 46.57 | element 11, asphere |
| 22 | 66.142 | d22 | air |  |
| 23 | 323.314 | 3.5 | 1.76182 / 26.52 | element 12 |
| 24 | -47.62 | 1.8 | air |  |
| 25 | -26.644 | 2 | 1.804 / 46.57 | element 13, asphere |
| 26 | 330.698 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 1.566E-05 | 1.5389E-08 | -3.4018E-10 | 2.3221E-12 |
| 21 | 0 | -6.9516E-06 | -3.7838E-08 | 1.8367E-10 | -1.5531E-12 |
| 25 | 0 | 7.9001E-06 | 1.7288E-08 | -7.5567E-11 | 5.2462E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7 | mm | 0.2346 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 75.5 | mm | 0.302 | printed | Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.3 | mm | 0.453 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 145.5 | mm | 0.582 | printed | Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.5 | mm | 0.873 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints ".+-." for "x" before the powers of ten of the aspheric terms.
- The patent prints P = 1 + K.
- The table was read by an AI from the text of the patent and traced before it was taken.
