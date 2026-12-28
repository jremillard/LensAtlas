# Zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.85 to 2.88

- lens: US10969564B2/data-2
- source: US10969564B2
- example: Numerical Data 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 42.7
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 10.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 6 aspheric surfaces. The focal length is 9.06 to 42.7 mm at f/1.85 to 2.88, with a
half field of 35.52 to 10.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d11 | d12 | d18 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.7 | 9.67 | 6.14 | 5.95 | 4.27 | 2.57 | 2.46 |
| 2 | 20.04 | 2.54 | 20.7 | 7.15 | 0.46 | 5.05 | 4.83 | 6.88 | 4.27 | 6.54 |
| 3 | 42.7 | 2.88 | 10.47 | 16.68 | 0.45 | 0.45 | 1 | 13.39 | 7.62 | 3.61 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.71 | 0.85 | 1.95906 / 17.5 | element 1 |
| 2 | 20.927 | 4.38 | 1.83481 / 42.7 | element 2 |
| 3 | 209.495 | d3 | air |  |
| 4 | 114.307 | 0.6 | 1.804 / 46.6 | element 3 |
| 5 | 10.031 | 3.68 | air |  |
| 6 | -49.811 | 0.5 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 38.37 | 0.05 | air | asphere |
| 8 | 22.886 | 1.74 | 1.95906 / 17.5 | element 5 |
| 9 | -109.634 | 0.82 | air |  |
| 10 | -21.9 | 0.4 | 1.83481 / 42.7 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 15.517 | 2.31 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -66.096 | 0.1 | air | asphere |
| 15 | 13.213 | 2.3 | 1.883 / 40.8 | element 8 |
| 16 | -267.189 | 0.4 | 1.85478 / 24.8 | element 9 |
| 17 | 9.452 | 2.22 | air |  |
| 18 | infinity | d18 | air |  |
| 19 | 19.414 | 2.15 | 1.59282 / 68.6 | element 10 |
| 20 | -388.457 | d20 | air |  |
| 21 | 36.272 | 1.58 | 1.55332 / 71.7 | element 11, asphere |
| 22 | -101.493 | d22 | air |  |
| 23 | -19.241 | 0.5 | 1.80518 / 25.4 | element 12 |
| 24 | 69.918 | 0.05 | air |  |
| 25 | 16.052 | 2.87 | 1.85135 / 40.1 | element 13, asphere |
| 26 | 85.135 | d26 | air |  |
| 27 | infinity | 1.2 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -4.65934E-06 | 4.38122E-08 | -6.81216E-09 | -2.18082E-11 |
| 7 | 0 | -9.12074E-06 | 1.49732E-07 | -5.99692E-09 | -8.4947E-11 |
| 13 | 0 | -4.111E-05 | 1.81977E-07 | 1.0365E-09 | 1.88368E-11 |
| 14 | 0 | 2.16197E-05 | 7.33267E-08 | 3.42534E-09 | 0 |
| 21 | 0 | -2.60024E-05 | -2.2212E-07 | 4.76418E-10 | -1.80435E-11 |
| 25 | 0 | -4.90844E-05 | 2.8181E-07 | 1.83805E-10 | -8.25789E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.04 | mm | 0.0802 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.33 | mm | 0.0333 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.7 deg, position 2 | 7.57 | mm | 0.151 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 42.7 | mm | 0.171 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.4 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.47 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.61175), `ih_2` (calculated 7.25289), `ih_3` (calculated
  8.40814): the printed height is that without distortion.
