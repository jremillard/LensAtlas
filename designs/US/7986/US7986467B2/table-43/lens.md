# Zoom lens, 6 elements, 4 to 11.43 mm, f/2.87 to 5.6

- lens: US7986467B2/table-43
- source: US7986467B2
- example: Table 43, TABLE-US-00043 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4 to 11.43
- f_number: 2.87 to 5.6
- half_field_deg: 30.7 to 10.95
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 7 aspheric surfaces. The focal length is 4 to 11.43 mm at f/2.87 to 5.6, with a half field of
30.7 to 10.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7. The patent says that the rim of this lens on the object side is the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d6 | d10 | d12 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 2.87 | 30.7 | 1.2 | 7.07 | 2.91 | 1.65 |
| 2 | 6.76 | 3.88 | 17.9 | 2.71 | 3.01 | 5.69 | 1.42 |
| 3 | 11.43 | 5.6 | 10.95 | 1.2 | 0.5 | 10.03 | 1.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.375 | 5.7 | 1.834 / 37.3 | element 1, asphere |
| 2 | infinity | 0.2 | air |  |
| 3 | 10.751 | 1.3 | 1.583 / 30 | element 2 |
| 4 | -14.899 | d4 | air | asphere |
| 5 | -6.014 | 0.5 | 1.53 / 55.8 | element 3, asphere |
| 6 | -80.168 | d6 | air |  |
| 7 | 3.309 | 1.5 | 1.583 / 59.5 | element 4, asphere, stop |
| 8 | -5.511 | 0.4 | air | asphere |
| 9 | 8.413 | 1.4 | 1.821 / 24.1 | element 5 |
| 10 | 2.153 | d10 | air | asphere |
| 11 | -7.699 | 1.47 | 1.53 / 55.8 | element 6 |
| 12 | -2.972 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.517 / 64.2 |  |
| 14 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.591E-03 | 2.435E-05 | -2.102E-06 | 6.452E-08 |
| 4 | 0 | 1.004E-03 | -2.383E-05 | 6.268E-06 | -3.38E-07 |
| 5 | 0 | 6.955E-04 | -3.026E-05 | 1.231E-05 | -1.212E-06 |
| 7 | 0 | -3.196E-03 | -2.774E-05 | -7.875E-05 | 5.035E-06 |
| 8 | 0 | 8.604E-03 | -1.117E-03 | 7.686E-05 | 0 |
| 10 | 0 | -8.872E-03 | 1.42E-03 | 4.231E-04 | -3.738E-04 |
| 12 | 0 | 8.084E-03 | 5.831E-04 | -1.224E-04 | 1.494E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00043 or the text next to it |
| f_2 | focal length | position 2 | 6.76 | mm | 0.027 | printed | TABLE-US-00043 or the text next to it |
| f_3 | focal length | position 3 | 11.43 | mm | 0.0457 | printed | TABLE-US-00043 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
