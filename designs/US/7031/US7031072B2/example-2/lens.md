# Zoom lens, 11 elements, 4.61 to 44.51 mm, f/1.85 to 2.25

- lens: US7031072B2/example-2
- source: US7031072B2
- example: Numerical example 2, table 2 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 44.51
- f_number: 1.85 to 2.25
- half_field_deg: 28.45 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 11 elements and 1 aspheric surface. The focal length is 4.61
to 44.51 mm at f/1.85 to 2.25, with a half field of 28.45 to 3.2 degrees. The table gives 3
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
| 1 | 4.61 | 1.85 | 28.45 | 0.56 | 14.9 | 4.33 | 7.189626 |
| 2 | 19.54 | not given | not given | 11.28 | 4.18 | 1.66 | 9.865141 |
| 3 | 44.51 | 2.25 | 3.2 | 14.85 | 0.61 | 5.87 | 5.666351 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.91 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 19.635 | 4.55 | 1.6968 / 55.5 | element 2 |
| 3 | -1873.266 | 0.17 | air |  |
| 4 | 17.371 | 2.84 | 1.6968 / 55.5 | element 3 |
| 5 | 46.27 | d5 | air |  |
| 6 | 38.944 | 0.7 | 1.83481 / 42.7 | element 4 |
| 7 | 5.932 | 1.86 | air |  |
| 8 | -15.61 | 0.7 | 1.7725 / 49.6 | element 5 |
| 9 | 9.951 | 1.6 | air |  |
| 10 | 13.551 | 1.2 | 1.92286 / 18.9 | element 6 |
| 11 | 72.871 | d11 | air |  |
| 12 | 7.926 | 2.43 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -137.153 | 1.1 | air |  |
| 14 | infinity | 1.78 | air | stop |
| 15 | 16.99 | 0.7 | 1.84666 / 23.9 | element 8 |
| 16 | 7.211 | 0.42 | air |  |
| 17 | 13.538 | 1.45 | 1.60311 / 60.6 | element 9 |
| 18 | -50.098 | d18 | air |  |
| 19 | 11.466 | 2.25 | 1.6968 / 55.5 | element 10 |
| 20 | -11.466 | 0.5 | 1.80518 / 25.4 | element 11 |
| 21 | -67.24 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.78438 | -4.8127E-05 | -2.0478E-06 | 1.5028E-07 | -3.2194E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | Numerical example 2, table 2 in text.md |
| f_2 | focal length | position 2 | 19.54 | mm | 0.0782 | printed | Numerical example 2, table 2 in text.md |
| f_3 | focal length | position 3 | 44.51 | mm | 0.178 | printed | Numerical example 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A filter plate (2.82 mm or similar) follows between the last lens and the image. The table does
  not print the space in front of it, so it is left out; it does not change the focal lengths.
- The table was read by an AI from the text of the patent and traced before it was taken.
