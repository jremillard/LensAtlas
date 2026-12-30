# Projection lens, 14 elements, 9.69 mm, f/2.3

- lens: US7965449B2/example-2
- source: US7965449B2
- example: Table 2 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.69
- f_number: 2.3
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.69 mm at f/2.3, with a half field of
50.9 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.69 | infinity | 2.3 | 50.9 | 13.91 | 27.2 | 0.009508113 |
| 2 | 9.69 | 1200 | 2.3 | 50.9 | 12.81 | 28.3 | 0.006822468 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.429 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -240.742 | 10 | air | asphere |
| 3 | 44.584 | 2.2 | 1.51633 / 64.1 | element 2 |
| 4 | 24.558 | 7.95 | air |  |
| 5 | 129.727 | 1.8 | 1.80518 / 25.5 | element 3 |
| 6 | 17.54 | d6 | air |  |
| 7 | -38.292 | 1.54 | 1.60311 / 60.7 | element 4 |
| 8 | 26.038 | 6 | 1.69895 / 30.1 | element 5 |
| 9 | -92.825 | d9 | air |  |
| 10 | 39.091 | 5 | 1.76182 / 26.6 | element 6 |
| 11 | 234.299 | 1 | air |  |
| 12 | infinity | 7.93 | air | stop |
| 13 | 22.834 | 1.21 | 1.7725 / 49.6 | element 7 |
| 14 | 17.241 | 6.44 | 1.48749 / 70.4 | element 8 |
| 15 | -42.943 | 0.62 | air |  |
| 16 | -28.572 | 1.73 | 1.7725 / 49.6 | element 9 |
| 17 | 35.988 | 6.55 | 1.5168 / 64.2 | element 10 |
| 18 | -22.212 | 4.3 | air |  |
| 19 | -67.02 | 3 | 1.51007 / 56.2 | element 11, asphere |
| 20 | -26.862 | 0.31 | air | asphere |
| 21 | -27.168 | 1.5 | 1.8061 / 33.3 | element 12 |
| 22 | 22.915 | 8.89 | 1.497 / 81.6 | element 13 |
| 23 | -40.482 | 0.4 | air |  |
| 24 | 49.274 | 9.54 | 1.497 / 81.6 | element 14 |
| 25 | -29.548 | 12.2 | air |  |
| 26 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 3.5901788E-04 | 7.1705899E-06 | -3.4814398E-07 | 1.8047821E-09 | 1.0355245E-10 | -3.3986528E-13 | -2.1942353E-14 | -2.4118609E-16 | 3.4766505E-18 | 8.5829972E-20 |
| 2 | -4.7978309 | 4.0754623E-04 | 8.7196204E-08 | -8.3667817E-08 | -1.4025236E-09 | -2.8280275E-11 | -6.9314746E-15 | 1.9850066E-14 | 4.7298344E-16 | 4.6816756E-18 | -2.9972958E-19 |
| 19 | -1 | 0 | -5.5028608E-05 | -3.210303E-06 | -2.6170943E-08 | 1.8102967E-08 | -2.1669377E-09 | 2.5230984E-12 | -1.2527294E-13 | 0 | 0 |
| 20 | -1 | 0 | -3.323119E-05 | -1.1148841E-06 | -1.0323282E-07 | -4.1577161E-09 | 1.3684313E-09 | -1.3165964E-10 | 1.0519939E-12 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.69 | mm | 0.0388 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The rays of this example come to a less sharp focus than those of the other seven (blur 1 % of the
  focal length on the screen against 0.2 %). One digit of the aspheric terms of surface 20 may be a
  misprint, such as A4; the text does not decide it. The table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
