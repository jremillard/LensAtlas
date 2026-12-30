# Zoom lens, 8 elements, 5.15 to 38.82 mm, f/3.03 to 6.08

- lens: US8643959B2/table-1
- source: US8643959B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 38.82
- f_number: 3.03 to 6.08
- half_field_deg: 32.91 to 5.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 8 elements and 4 aspheric surfaces. The focal length is 5.15 to 38.82 mm at
f/3.03 to 6.08, with a half field of 32.91 to 5.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.03 | 32.91 | 0.42 | 13.98 | 4.69 | 3.02 | 1.05775 |
| 2 | 10.46 | 3.49 | 19.57 | 5.41 | 6.46 | 4.88 | 5.52 | 1.05252 |
| 3 | 38.82 | 6.08 | 5.7 | 12.22 | 0.68 | 20.33 | 3.46 | 1.05379 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 18.275 | 0.6 | 1.92286 / 18.9 | element 1 |
| 3 | 14.029 | 2.75 | 1.77250 / 49.6 | element 2 |
| 4 | 94.141 | d4 | air |  |
| 5 | 247.891 | 0.5 | 1.85135 / 40.1 | element 3 |
| 6 | 5.824 | 2.65 | air | asphere |
| 7 | -21.004 | 0.4 | 1.48749 / 70.2 | element 4 |
| 8 | 17.123 | 0.1 | air |  |
| 9 | 9.825 | 1.08 | 1.95906 / 17.5 | element 5 |
| 10 | 20.517 | d10 | air |  |
| 11 | infinity | -0.4 | air |  |
| 12 | 4.786 | 1.55 | 1.76802 / 49.2 | element 6, asphere |
| 13 | -40.494 | 0.2 | air | asphere |
| 14 | infinity | 0 | air | stop |
| 15 | 6.204 | 0.45 | 1.92286 / 18.9 | element 7 |
| 16 | 3.471 | 1 | air |  |
| 17 | infinity | 0 | air |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | 11.620 | 1.71 | 1.58313 / 59.4 | element 8, asphere |
| 21 | -3000.000 | d21 | air |  |
| 22 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0.0362105 | -3.21235E-05 | 4.34339E-06 | -1.89145E-07 |
| 12 | -0.66859 | -1.96155E-04 | -3.71688E-05 | -2.24966E-06 |
| 13 | 0 | 1.87374E-04 | -6.47688E-05 | 0 |
| 20 | -0.923793 | 2.11181E-05 | 2.71907E-06 | -5.37025E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.46 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 38.82 | mm | 0.155 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.7 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
