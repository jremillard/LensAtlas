# Zoom lens, 10 elements, 1 to 9.1 mm, f/1.85 to 2.71

- lens: US7199941B2/table-13
- source: US7199941B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.1
- f_number: 1.85 to 2.71
- half_field_deg: 32.86 to 3.325
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens". It has 10 elements and 2 aspheric
surfaces. The focal length is 1 to 9.1 mm at f/1.85 to 2.71, with a half field of 32.86 to 3.325
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 32.86 | 0.145 | 2.9 | 0.926 | 1.092 |
| 2 | 4.09 | 2.15 | 7.505 | 2.129 | 0.919 | 0.255 | 1.763 |
| 3 | 9.1 | 2.71 | 3.325 | 2.9 | 0.145 | 1.171 | 0.848 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3075 | 0.145 | 1.92286 / 20.9 | element 1 |
| 2 | 4.0794 | 0.545 | 1.69680 / 55.5 | element 2 |
| 3 | -72.8238 | 0.036 | air |  |
| 4 | 3.9157 | 0.376 | 1.88300 / 40.8 | element 3 |
| 5 | 15.2199 | d5 | air |  |
| 6 | 15.2199 | 0.073 | 1.88300 / 40.8 | element 4 |
| 7 | 1.4668 | 0.305 | air |  |
| 8 | -1.5816 | 0.073 | 1.80420 / 46.5 | element 5 |
| 9 | 1.4531 | 0.32 | 1.84666 / 23.8 | element 6 |
| 10 | -7.3405 | d10 | air |  |
| 11 | infinity | 0.364 | air | stop |
| 12 | 1.5139 | 1.273 | 1.68893 / 31.2 | element 7, asphere |
| 13 | -6.5615 | 0.273 | 1.92286 / 20.9 | element 8 |
| 14 | 1.6000 | 0.12 | air |  |
| 15 | 2.9631 | 0.331 | 1.62041 / 60.3 | element 9 |
| 16 | -4.6916 | d16 | air |  |
| 17 | 1.7076 | 0.509 | 1.48749 / 70.4 | element 10, asphere |
| 18 | -6.6938 | d18 | air |  |
| 19 | infinity | 0.373 | 1.55671 / 58.6 | prism, filter or cover glass |
| 20 | infinity | 0.704 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | -0.13486 | -1.80352E-02 | -5.4577E-03 | 0 |
| 17 | 0.21158 | -3.39311E-02 | -4.06139E-03 | 2.3976E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0063 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.704 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 4.09 | mm | 0.0164 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.704 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 9.1 | mm | 0.0364 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.704 | mm | 0.00841 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
