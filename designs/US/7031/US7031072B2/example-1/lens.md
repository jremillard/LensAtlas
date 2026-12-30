# Zoom lens, 11 elements, 4.61 to 44.51 mm, f/1.85 to 2.26

- lens: US7031072B2/example-1
- source: US7031072B2
- example: Numerical example 1, table 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 44.51
- f_number: 1.85 to 2.26
- half_field_deg: 28.45 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 11 elements and 1 aspheric surface. The focal length is 4.61
to 44.51 mm at f/1.85 to 2.26, with a half field of 28.45 to 3.2 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 1.85 | 28.45 | 0.56 | 14.61 | 4.41 | 7.17096 |
| 2 | 19.53 | not given | not given | 11.07 | 4.11 | 1.86 | 9.723491 |
| 3 | 44.51 | 2.26 | 3.2 | 14.57 | 0.61 | 5.94 | 5.637008 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.786 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 19.031 | 4.6 | 1.6968 / 55.5 | element 2 |
| 3 | 1433.938 | 0.17 | air |  |
| 4 | 17.19 | 2.86 | 1.6968 / 55.5 | element 3 |
| 5 | 46.412 | d5 | air |  |
| 6 | 37.651 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 5.925 | 1.81 | air |  |
| 8 | -16.833 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 9.13 | 1.59 | air |  |
| 10 | 12.637 | 1.2 | 1.92286 / 18.9 | element 6 |
| 11 | 53.33 | d11 | air |  |
| 12 | 8.204 | 2.42 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -67.411 | 1.04 | air |  |
| 14 | infinity | 1.71 | air | stop |
| 15 | 16.48 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 7.376 | 0.47 | air |  |
| 17 | 16.155 | 1.3 | 1.60311 / 60.6 | element 9 |
| 18 | -56.332 | d18 | air |  |
| 19 | 11.744 | 2.5 | 1.6968 / 55.5 | element 10 |
| 20 | -9.481 | 0.7 | 1.80518 / 25.4 | element 11 |
| 21 | -39.336 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.99537 | -1.7401E-05 | -2.2296E-06 | 1.6753E-07 | -3.7334E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | Numerical example 1, table 1 in text.md |
| f_2 | focal length | position 2 | 19.53 | mm | 0.0781 | printed | Numerical example 1, table 1 in text.md |
| f_3 | focal length | position 3 | 44.51 | mm | 0.178 | printed | Numerical example 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A filter plate (2.82 mm or similar) follows between the last lens and the image. The table does
  not print the space in front of it, so it is left out; it does not change the focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
