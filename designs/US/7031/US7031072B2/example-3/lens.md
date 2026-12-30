# Zoom lens, 12 elements, 4.93 to 67.82 mm, f/1.85 to 3

- lens: US7031072B2/example-3
- source: US7031072B2
- example: Numerical example 3, table 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.93 to 67.82
- f_number: 1.85 to 3
- half_field_deg: 28.3 to 2.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and an image pickup
apparatus including the same". It has 12 elements and 1 aspheric surface. The focal length is 4.93
to 67.82 mm at f/1.85 to 3, with a half field of 28.3 to 2.25 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 4.93 | 1.85 | 28.3 | 0.55 | 19.73 | 6.43 | 7.981387 |
| 2 | 33.61 | not given | not given | 16.71 | 3.57 | 2.5 | 11.91419 |
| 3 | 67.82 | 3 | 2.25 | 19.56 | 0.72 | 8.98 | 5.445654 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.218 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 23.729 | 4.31 | 1.6968 / 55.5 | element 2 |
| 3 | -841.125 | 0.17 | air |  |
| 4 | 20.216 | 2.63 | 1.6968 / 55.5 | element 3 |
| 5 | 43.36 | d5 | air |  |
| 6 | 24.393 | 0.7 | 1.84666 / 23.9 | element 4 |
| 7 | 5.461 | 2.75 | air |  |
| 8 | -13.852 | 0.6 | 1.834 / 37.2 | element 5 |
| 9 | 27.358 | 0.42 | air |  |
| 10 | 12.638 | 2.56 | 1.92286 / 18.9 | element 6 |
| 11 | -12.638 | 0.18 | air |  |
| 12 | -10.034 | 0.6 | 1.7495 / 35.3 | element 7 |
| 13 | 39.73 | d13 | air |  |
| 14 | 13.131 | 2.19 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -47.331 | 1.26 | air |  |
| 16 | infinity | 3.67 | air | stop |
| 17 | 21.536 | 0.65 | 1.92286 / 18.9 | element 9 |
| 18 | 9.461 | 0.22 | air |  |
| 19 | 12.725 | 1.79 | 1.48749 / 70.2 | element 10 |
| 20 | -93.334 | d20 | air |  |
| 21 | 14.705 | 2.18 | 1.744 / 44.8 | element 11 |
| 22 | -14.705 | 0.6 | 1.84666 / 23.9 | element 12 |
| 23 | -58.034 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.2114 | -2.5311E-05 | -1.7785E-07 | 9.1307E-09 | -1.1309E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.93 | mm | 0.0197 | printed | Numerical example 3, table 3 in text.md |
| f_2 | focal length | position 2 | 33.61 | mm | 0.134 | printed | Numerical example 3, table 3 in text.md |
| f_3 | focal length | position 3 | 67.82 | mm | 0.271 | printed | Numerical example 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A filter plate (2.82 mm or similar) follows between the last lens and the image. The table does
  not print the space in front of it, so it is left out; it does not change the focal lengths.
- The radius of surface 22 is printed 14.705, the same as surface 21. It is taken as -14.705: only
  then do all focal lengths agree with the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
