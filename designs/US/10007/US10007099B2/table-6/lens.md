# Zoom lens, 12 elements, 14 to 70 mm, f/3.6 to 5.7

- lens: US10007099B2/table-6
- source: US10007099B2
- example: TABLE-US-00006 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 70
- f_number: 3.6 to 5.7
- half_field_deg: 37.686 to 8.783
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 12 elements and 6 aspheric surfaces. The focal length
is 14 to 70 mm at f/3.6 to 5.7, with a half field of 37.686 to 8.783 degrees. The table gives 3
positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 3.6 | 37.686 | 1.272 | 19.335 | 8.004 | 2.803 | 11.281 | 1.076 |
| 2 | 31.3 | 5 | 19.061 | 6.723 | 6.96 | 6.147 | 4.66 | 22.494 | 1.055 |
| 3 | 70 | 5.7 | 8.783 | 20.278 | 1.97 | 7.344 | 3.463 | 22.266 | 0.991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.831 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 31.030 | 5.572 | 1.49700 / 81.61 | element 2 |
| 3 | 179.398 | 0.3 | air |  |
| 4 | 27.841 | 4.571 | 1.69680 / 55.48 | element 3 |
| 5 | 87.175 | d5 | air |  |
| 6 | 156.065 | 1.2 | 1.91082 / 35.25 | element 4 |
| 7 | 9.247 | 5.536 | air |  |
| 8 | -39.150 | 0.8 | 1.77250 / 49.65 | element 5 |
| 9 | 23.322 | 0.501 | air |  |
| 10 | 22.052 | 2.974 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -42.991 | 1 | air | asphere |
| 12 | -35.026 | 0.8 | 1.49700 / 81.61 | element 7 |
| 13 | -152.535 | d13 | air |  |
| 14 | infinity | 0.93 | air | stop |
| 15 | 10.953 | 2.612 | 1.73077 / 40.50 | element 8, asphere |
| 16 | -76.558 | 1.646 | air | asphere |
| 17 | -324.973 | 1.001 | 1.90366 / 31.31 | element 9 |
| 18 | 7.913 | 4.597 | 1.49700 / 81.61 | element 10 |
| 19 | -21.398 | d19 | air |  |
| 20 | -65.511 | 2.648 | 1.58313 / 59.38 | element 11, asphere |
| 21 | -18.281 | d21 | air | asphere |
| 22 | -30.571 | 1 | 1.83481 / 42.72 | element 12 |
| 23 | 1223.683 | d23 | air |  |
| 24 | infinity | 4.2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 3.46391E-06 | 1.77182E-07 | -1.29219E-08 |
| 11 | 0 | -2.40172E-05 | 1.56016E-07 | -1.33631E-08 |
| 15 | 0 | -3.55272E-05 | -1.25475E-07 | 1.16889E-08 |
| 16 | 0 | 4.25279E-05 | 2.18514E-07 | 6.64296E-09 |
| 20 | 0 | -1.55759E-04 | -3.96523E-06 | 0 |
| 21 | 0 | -1.06996E-04 | -2.97413E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.076 | mm | 0.007 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.686 deg, position 1 | 9.696 | mm | 0.194 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 31.3 | mm | 0.125 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.055 | mm | 0.0157 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.061 deg, position 2 | 10.765 | mm | 0.215 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.991 | mm | 0.035 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.783 deg, position 3 | 10.98 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
