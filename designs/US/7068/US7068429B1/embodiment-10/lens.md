# Zoom lens, 11 elements, 6.33 to 17.9 mm, f/3.6 to 3.78

- lens: US7068429B1/embodiment-10
- source: US7068429B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.33 to 17.9
- f_number: 3.6 to 3.78
- half_field_deg: 31.2 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom optical system with a vibration correction
function and imaging device using the zoom optical system". It has 11 elements and 4 aspheric
surfaces. The focal length is 6.33 to 17.9 mm at f/3.6 to 3.78, with a half field of 31.2 to 10.9
degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d18 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.33 | 3.6 | 31.2 | 1 | 9.69 | 4.58 | 1.48 | 0.011003 |
| 2 | 17.9 | 3.78 | 10.9 | 8.62 | 2.07 | 2.24 | 3.82 | 0.009794 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.4629 | 0.85 | 1.92286 / 20.9 | element 1 |
| 2 | 17.2696 | 2.18 | air |  |
| 3 | infinity | 10.7 | 1.83481 / 42.7 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 45.7996 | 2.5 | 1.72916 / 54.7 | element 2 |
| 6 | -46.577 | 0.1 | air |  |
| 7 | 19.3917 | 2.43 | 1.713 / 53.9 | element 3 |
| 8 | -190.7457 | d8 | air |  |
| 9 | -31.3548 | 0.6 | 1.883 / 40.8 | element 4 |
| 10 | 6.828 | 1.24 | air |  |
| 11 | -18.0172 | 0.61 | 1.5168 / 64.2 | element 5 |
| 12 | 6.8686 | 1.79 | 1.84666 / 23.8 | element 6 |
| 13 | 52.3656 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 6.1596 | 2 | 1.50842 / 56.4 | element 7, asphere |
| 16 | -34.2194 | 0.3 | air | asphere |
| 17 | 6.5854 | 0.6 | 1.84666 / 23.8 | element 8 |
| 18 | 5.2626 | d18 | air |  |
| 19 | 8.0016 | 0.6 | 1.92286 / 18.9 | element 9 |
| 20 | 5 | 2.86 | 1.48749 / 70.2 | element 10 |
| 21 | -16.8251 | d21 | air |  |
| 22 | -19.3552 | 1 | 1.56865 / 58.6 | element 11, asphere |
| 23 | 453.839 | 7.3 | air | asphere |
| 24 | infinity | 1 | 1.5168 / 64.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.3546963 | -1.8134249E-04 | 1.4711254E-06 | 6.1446559E-07 | -5.1167734E-09 |
| 16 | 0.0003611 | 2.6156853E-04 | 7.4965288E-06 | 2.6789629E-07 | 1.0390609E-08 |
| 22 | 0.0686725 | -1.5820284E-04 | -1.380844E-05 | -1.4693717E-07 | 9.5170373E-09 |
| 23 | -0.4439184 | 2.5826125E-04 | -2.268253E-05 | 4.5503889E-07 | -1.7622664E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 17.9 | mm | 0.0716 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
