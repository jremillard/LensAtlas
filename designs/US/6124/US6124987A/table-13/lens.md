# Zoom lens, 6 elements, 6.70301 to 18.7314 mm, f/3.5 to 5.6

- lens: US6124987A/table-13
- source: US6124987A
- example: Example 5, table 13
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 6.70301 to 18.7314
- f_number: 3.5 to 5.6
- half_field_deg: 30.8 to 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a small image sensor, by Fuji, with 9 aspheric surfaces. A negative group in
front and a positive group behind move for zooming; the last lens alone moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d11 | d13 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.70301 | 3.5 | 30.8 | 17.68941 | 3.90536 | 1.50016 | 1.005629 |
| 2 | infinity | not given | not given | not given | 6.48512 | 3.90536 | 5.82729 | 1.000515 |
| 3 | infinity | 18.7314 | 5.6 | 12.1 | 1.49746 | 3.90536 | 11.21016 | 0.988174 |
| 4 | 500 | not given | not given | not given | 17.68941 | 3.75113 | 1.65378 | 1.006077 |
| 5 | 500 | not given | not given | not given | 6.48512 | 3.56094 | 6.17119 | 1.001768 |
| 6 | 500 | not given | not given | not given | 1.49746 | 3.18851 | 11.927 | 0.988704 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.75967 | 0.8 | 1.8042 / 46.5 | element 1, asphere |
| 2 | 6.12408 | 2.413288 | air |  |
| 3 | 10.5718 | 1.781654 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 17.283 | d4 | air | asphere |
| 5 | 6.12247 | 1.796105 | 1.598696 / 60.97 | element 3, asphere |
| 6 | 217.91165 | 0.270118 | air | asphere |
| 7 | infinity | 2.229062 | air | stop |
| 8 | 6.75668 | 1.505886 | 1.72178 / 51 | element 4, asphere |
| 9 | 37.21486 | 0.322557 | air | asphere |
| 10 | -32.11284 | 0.8 | 1.84666 / 23.8 | element 5 |
| 11 | 5.51958 | d11 | air |  |
| 12 | 13.30602 | 3.086894 | 1.674753 / 31.78 | element 6, asphere |
| 13 | -104.66604 | d13 | air | asphere |
| 14 | infinity | 2.9 | 1.5168 / 64.17 | glass plate |
| 15 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.01131 | 3.60401E-04 | -1.081E-05 | 2.07464E-07 | -1.52878E-09 |
| 3 | -0.156196 | -7.3525E-04 | 2.80241E-06 | 1.57238E-08 | -9.12428E-09 |
| 4 | 0.038156 | -7.71077E-04 | -6.03721E-07 | -1.13844E-07 | -4.34769E-09 |
| 5 | -0.055479 | -4.86257E-05 | 4.67089E-06 | 2.16689E-07 | -1.10684E-07 |
| 6 | -1.2e-05 | -1.49226E-04 | 4.94609E-06 | 1.83529E-06 | -3.54009E-07 |
| 8 | 0.136297 | -9.32601E-04 | -4.73757E-05 | -3.83467E-06 | -1.21256E-06 |
| 9 | 0.000627 | 6.8903E-05 | -4.68294E-06 | -1.83805E-05 | -1.85506E-07 |
| 12 | 0.0119 | 1.6858E-04 | 2.98986E-05 | -3.57074E-06 | 1.56336E-07 |
| 13 | -2.1e-05 | 2.26226E-04 | 2.18076E-05 | -2.16609E-06 | 8.20725E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.70301 | mm | 0.0268120347 | printed | text of example 5 |
| f_3 | focal length | position 3 | 18.7314 | mm | 0.0749255688 | printed | text of example 5 |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -14.4697 | mm | 0.115757707 | printed | text of example 5 |
| f_g2 | focal length, rear group, surfaces 5 to 13, position 1 | position 1 | 11.6808 | mm | 0.0934462436 | printed | text of example 5 |
| f_e6 | focal length, element 6, surfaces 12 to 13 |  | 17.5523 | mm | 0.1404185889 | printed | text of example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheres is printed with 1 - K. In table 1 the numbers only bring the rays
  together as 1 + K, the usual form: K is taken as printed.
- Positions 1 to 3 are for an object at infinity, positions 4 to 6 for an object 500 mm from the
  lens (table 17). The patent prints no focal length for the middle position.
- The focal length of the last lens comes out 0.7 % longer than printed; the other focal lengths
  agree better.
- The radius of surface 3 is printed 10.57.180. It is read as 10.57180: with it the focal lengths of
  the lens and of the front group are the printed ones.
- The table was read by an AI from the text of the patent and traced before it was taken.
