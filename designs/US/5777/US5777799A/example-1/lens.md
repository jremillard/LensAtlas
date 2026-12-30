# Zoom lens, 10 elements, 39 to 145 mm, f/3.48 to 10.17

- lens: US5777799A/example-1
- source: US5777799A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 145
- f_number: 3.48 to 10.17
- half_field_deg: 29.08 to 8.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Three-lens-group zoom lens system having a
zoom ratio exceeding 3.5". It has 10 elements and 4 aspheric surfaces. The focal length is 39 to 145
mm at f/3.48 to 10.17, with a half field of 29.08 to 8.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.48 | 29.08 | 4 | 17.44 | 9.78 |
| 2 | 72.87 | 6.14 | 16.245 | 7.74 | 8.35 | 38 |
| 3 | 145 | 10.17 | 8.35 | 18.33 | 1.67 | 84.96 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -64.897 | 1.2 | 1.834 / 37.17 | element 1 |
| 2 | 104.299 | 3.6 | 1.64328 / 47.85 | element 2 |
| 3 | -56.711 | 0.2 | air |  |
| 4 | 35.515 | 4.2 | 1.48749 / 70.21 | element 3 |
| 5 | -184.792 | d5 | air |  |
| 6 | infinity | 1.5 | air | stop |
| 7 | -16.312 | 1.2 | 1.7725 / 49.6 | element 4 |
| 8 | 24.113 | 4 | 1.72825 / 28.46 | element 5 |
| 9 | -35.653 | 0.2 | air |  |
| 10 | 76.534 | 4 | 1.56384 / 60.7 | element 6, asphere |
| 11 | -11.699 | 0.8 | air | asphere |
| 12 | -10.971 | 1.2 | 1.78472 / 25.68 | element 7 |
| 13 | -64.816 | 4 | 1.72916 / 54.68 | element 8 |
| 14 | -13.244 | d14 | air |  |
| 15 | -41.453 | 3.4 | 1.80518 / 25.43 | element 9, asphere |
| 16 | -19.11 | 3.01 | air |  |
| 17 | -13.211 | 1.8 | 1.72916 / 54.68 | element 10, asphere |
| 18 | 78.906 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -5.5093E-05 | 7.7528E-06 | -2.4075E-07 | 2.7597E-09 |
| 11 | 0 | 2.1995E-05 | 7.8032E-06 | -2.4501E-07 | 2.8604E-09 |
| 15 | -0.1312 | 1.0339E-05 | -7.2126E-07 | 7.5599E-09 | -2.9398E-11 |
| 17 | -0.7595 | -2.0895E-05 | 1.1188E-06 | -9.451E-09 | 2.9644E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 9.78 | mm | 0.06 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 72.87 | mm | 0.291 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 38 | mm | 0.06 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 145 | mm | 0.58 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 84.96 | mm | 0.06 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -2.9644 x 10^-11 for A10 of surface 17. The minus sign is wrong: with +2.9644 x
  10^-11 the edge of the picture lies at the same height of 21.6 mm at all three positions and is
  sharp at the wide end, as printed the rays of the edge miss the last lens there.
- The table was read by an AI from the text of the patent and traced before it was taken.
