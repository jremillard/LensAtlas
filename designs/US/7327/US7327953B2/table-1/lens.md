# Zoom lens, 11 elements, 6.88 to 20.13 mm, f/3.6 to 4.33

- lens: US7327953B2/table-1
- source: US7327953B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 20.13
- f_number: 3.6 to 4.33
- half_field_deg: 30.15 to 10.41
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 11 elements
and 5 aspheric surfaces. The focal length is 6.88 to 20.13 mm at f/3.6 to 4.33, with a half field of
30.15 to 10.41 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.88 | 3.6 | 30.15 | 0.6 | 6.248 | 6.143 | 1.5 | 1.01135 |
| 2 | 11.75 | 3.82 | 17.69 | 3.953 | 2.894 | 4.137 | 3.506 | 1.00211 |
| 3 | 20.13 | 4.33 | 10.41 | 6.348 | 0.5 | 2.002 | 5.641 | 0.99741 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.314 | 0.65 | 1.92286 / 20.884 | element 1 |
| 2 | 11.460 | 1.706 | air |  |
| 3 | infinity | 10.4 | 1.84666 / 23.785 | prism, filter or cover glass |
| 4 | infinity | 0.3 | air |  |
| 5 | 13.444 | 2.041 | 1.76802 / 49.300 | element 2, asphere |
| 6 | -32.214 | d6 | air | asphere |
| 7 | 45.683 | 0.5 | 1.83500 / 42.984 | element 3 |
| 8 | 6.670 | 0.962 | air |  |
| 9 | -8.756 | 0.45 | 1.83500 / 42.984 | element 4 |
| 10 | 8.338 | 1.1 | 1.92286 / 20.884 | element 5 |
| 11 | 77.391 | d11 | air |  |
| 12 | 13.396 | 1.342 | 1.80611 / 40.734 | element 6, asphere |
| 13 | -22.669 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 9.726 | 2.058 | 1.58313 / 59.460 | element 7, asphere |
| 16 | -6.016 | 0.55 | 1.84666 / 23.785 | element 8 |
| 17 | -10.574 | d17 | air |  |
| 18 | -3257.375 | 0.5 | 1.84666 / 23.785 | element 9 |
| 19 | 4.886 | 1.2 | 1.49700 / 81.608 | element 10 |
| 20 | 7.983 | 4.929 | air |  |
| 21 | 12.428 | 1.71 | 1.84666 / 23.785 | element 11 |
| 22 | -102.038 | 2.2 | air |  |
| 23 | infinity | 1.7 | 1.51680 / 64.198 | prism, filter or cover glass |
| 24 | infinity | 1.12 | air |  |
| 25 | infinity | 0.5 | 1.51680 / 64.198 | prism, filter or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -8.40224E-05 | 1.08789E-06 | -2.74452E-08 | -2.769E-09 |
| 6 | 0 | -4.1128E-05 | 2.35427E-06 | -1.02904E-07 | -1.04317E-09 |
| 12 | 0 | -1.02097E-04 | -9.39322E-06 | 1.726E-06 | -9.85871E-08 |
| 13 | 0 | 4.10092E-05 | 4.30239E-06 | -2.07652E-07 | -2.29518E-10 |
| 15 | 0 | -3.53645E-04 | 1.99877E-05 | -2.90779E-06 | 1.60608E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.75 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.13 | mm | 0.0805 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 5 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
