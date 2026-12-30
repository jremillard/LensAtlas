# Zoom lens, 6 elements, 5.84 to 16.05 mm, f/2.9 to 5

- lens: US6785057B2/embodiment-2
- source: US6785057B2
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.84 to 16.05
- f_number: 2.9 to 5
- half_field_deg: 31.1 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Three-group zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 5.84 to 16.05 mm at f/2.9 to 5, with a half
field of 31.1 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 5.84 | 2.9 | 31.1 | 14.2 | 6.12 | 0.6959044 |
| 2 | 9.69 | not given | not given | 7.11 | 10.37 | 0.6956493 |
| 3 | 16.05 | 5 | 11.9 | 2.85 | 17.4 | 0.6818477 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.521 | 1 | 1.80348 / 40.4 | element 1, asphere |
| 2 | 4.5009 | 2.24 | air | asphere |
| 3 | 8.2926 | 1.91 | 1.92286 / 20.9 | element 2 |
| 4 | 14.3578 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.4504 | 3.38 | 1.6968 / 55.5 | element 3 |
| 7 | -5.4504 | 0.56 | 1.64769 / 33.8 | element 4 |
| 8 | 7.305 | 0.2 | air |  |
| 9 | 4.9983 | 0.95 | 1.50869 / 56 | element 5, asphere |
| 10 | 6.1706 | d10 | air | asphere |
| 11 | 17.4663 | 1.87 | 1.48749 / 70.2 | element 6 |
| 12 | -31.7154 | 3.43 | air |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.897722 | -4.267753E-04 | 1.584805E-05 | -2.595439E-07 | 1.597127E-09 |
| 2 | -1.302062 | 4.537918E-04 | 1.219269E-05 | 4.610195E-07 | -1.312182E-08 |
| 9 | -0.858221 | 9.503975E-04 | 4.71345E-05 | -6.622317E-05 | 2.438356E-06 |
| 10 | -7.084744 | 7.852092E-03 | -1.797004E-04 | -2.113089E-05 | -1.514149E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.84 | mm | 0.0234 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 16.05 | mm | 0.0642 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The K of the patent is 1 for a sphere (its equation has 1 - K C² Y²): only with this reading does
  the light focus at full aperture. The table here gives K - 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
