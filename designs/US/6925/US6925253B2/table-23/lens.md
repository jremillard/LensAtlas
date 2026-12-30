# Zoom lens for a digital still camera, 5.298-15.932 mm, f/2.66-4.7, table 23

- lens: US6925253B2/table-23
- source: US6925253B2
- example: Table 23 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.298 to 15.932
- f_number: 2.66 to 4.7
- half_field_deg: 31.94 to 11.37
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens and electronic
still camera using it". It has 10 elements and 3 aspheric surfaces. The focal length is 5.298 to
15.932 mm at f/2.66 to 4.7, with a half field of 31.94 to 11.37 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.298 | 2.66 | 31.94 | 18.418 | 3.959 | 0.985 | 2.534689 |
| 2 | 9.194 | 3.4 | 19.34 | 7.232 | 8.99 | 0.985 | 2.534139 |
| 3 | 15.932 | 4.7 | 11.37 | 0.8 | 17.69 | 0.985 | 2.532707 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.499 | 1.27 | 1.7725 / 49.6 | element 1 |
| 2 | 6.218 | 2.503 | air |  |
| 3 | 30.438 | 1.15 | 1.60602 / 57.8 | element 2 |
| 4 | 9.764 | 2.69 | air | asphere |
| 5 | 14.544 | 2.146 | 1.74077 / 27.8 | element 3 |
| 6 | 49.311 | d6 | air |  |
| 7 | infinity | 1.5 | air | stop |
| 8 | 9.532 | 2.24 | 1.66549 / 55.4 | element 4, asphere |
| 9 | -683.506 | 1.475 | air |  |
| 10 | 8.561 | 2.2 | 1.6968 / 55.5 | element 5 |
| 11 | 79.56 | 0.98 | 1.80518 / 25.5 | element 6 |
| 12 | 5.817 | 1.016 | air |  |
| 13 | 40.428 | 2 | 1.60602 / 57.8 | element 7, asphere |
| 14 | -37.348 | d14 | air |  |
| 15 | 29.084 | 0.6 | 1.69895 / 30.1 | element 8 |
| 16 | 14.481 | 1.9 | 1.6968 / 55.5 | element 9 |
| 17 | -38.926 | d17 | air |  |
| 18 | infinity | 2.22 | 1.5168 / 64.2 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.277751 | -3.0324E-04 | -6.90554E-06 | 1.54388E-07 | -6.46978E-09 |
| 8 | -0.159505 | -7.09646E-05 | 2.70978E-06 | -4.13914E-07 | 1.78588E-08 |
| 13 | 0 | -3.17391E-04 | -1.28932E-05 | 4.70645E-08 | -1.08728E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.298 | mm | 0.0212 | printed | Table 23 in text.md |
| f_2 | focal length | position 2 | 9.194 | mm | 0.0368 | printed | Table 23 in text.md |
| f_3 | focal length | position 3 | 15.932 | mm | 0.0637 | printed | Table 23 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last block is the filter and cover glass. The patent does not print the distance from there to
  the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
