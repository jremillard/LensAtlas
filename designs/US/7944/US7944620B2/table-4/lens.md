# Zoom lens, 8 elements, 3 to 11.2 mm, f/3.4 to 2.8306

- lens: US7944620B2/table-4
- source: US7944620B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3 to 11.2
- f_number: 3.4 to 2.8306
- half_field_deg: 62.65 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Young Optics Inc. from the patent "Zoom lens". It has 8 elements and 2 aspheric
surfaces. The focal length is 3 to 11.2 mm at f/3.4 to 2.8306, with a half field of 62.65 to 15.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3 | 3.4 | 62.65 | 10.1546 | 10.2358 | 5.44702 |
| 2 | 7.8 | 30.4 | 21.9 | 1.5 | 4.5436 | 11.13101 |
| 3 | 11.2 | 2.8306 | 15.2 | 2.8306 | 0.5 | 15.15915 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.08 | 1 | 1.834 / 37.1 | element 1 |
| 2 | 5.62 | 4.0909 | air |  |
| 3 | -19.18 | 1 | 1.804 / 46.5 | element 2 |
| 4 | 22.12 | 0.1 | air |  |
| 5 | 14.42 | 2.1652 | 1.9229 / 18.8 | element 3 |
| 6 | infinity | d6 | air |  |
| 7 | infinity | 0.175 | 1.5168 / 64.1 | prism, filter or cover glass |
| 8 | infinity | 0 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.32 | 2.6204 | 1.6899 / 52.5 | element 4, asphere |
| 11 | -63.98 | 0.1 | air | asphere |
| 12 | 15.47 | 1 | 1.8467 / 23.7 | element 5 |
| 13 | 7.26 | 4.1 | 1.6968 / 55.5 | element 6 |
| 14 | -16.93 | 0.1 | air |  |
| 15 | 21.09 | 1.2726 | 1.8340 / 37.1 | element 7 |
| 16 | 4 | 2.9754 | 1.4875 / 70.2 | element 8 |
| 17 | 23.19 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.0401E-05 | -2.0018E-06 | 5.2062E-08 | -3.5733E-09 |
| 11 | 0 | 3E-04 | 1.0038E-06 | -7.8727E-08 | -1.545E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3 | mm | 0.51 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 7.8 | mm | 0.0512 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 11.2 | mm | 0.057 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
