# Zoom lens, 10 elements, 4.39 to 20.45 mm, f/46.08 to 4.12

- lens: US7864441B2/table-19
- source: US7864441B2
- example: TABLE-US-00019 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 20.45
- f_number: 46.08 to 4.12
- half_field_deg: 48.65 to 11.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 10 elements and 7 aspheric surfaces. The focal length is 4.39 to 20.45 mm at f/46.08
to 4.12, with a half field of 48.65 to 11.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 46.08 | 48.65 | 0.6 | 9.57 | 9.86 | 1.8 | 2.97 |
| 2 | 9.38 | 57.61 | 23.04 | 5.83 | 4.34 | 6.04 | 5.99 | 2.6 |
| 3 | 20.45 | 4.12 | 11.15 | 9.67 | 0.5 | 1.05 | 10.93 | 2.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 2.00069 / 25.46 | element 1 |
| 2 | 11.397 | 2.42 | air | asphere |
| 3 | infinity | 9.5 | 1.90366 / 31.32 | prism, filter or cover glass |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.943 | 2.8 | 1.69680 / 55.53 | element 2, asphere |
| 6 | -13.861 | d6 | air | asphere |
| 7 | -21.431 | 0.69 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 18.210 | 0.34 | air |  |
| 9 | 43.100 | 1.5 | 1.92286 / 20.88 | element 4 |
| 10 | -13.479 | 0.7 | 1.88300 / 40.76 | element 5 |
| 11 | 18.361 | d11 | air |  |
| 12 | 6.504 | 1.3 | 1.59551 / 39.24 | element 6, asphere |
| 13 | 9.104 | 0.63 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.779 | 3.72 | 1.49700 / 81.54 | element 7, asphere |
| 16 | -10.481 | 0.15 | air | asphere |
| 17 | 11.752 | 3.13 | 1.77377 / 47.17 | element 8 |
| 18 | -12.412 | 1.42 | 2.00330 / 28.27 | element 9 |
| 19 | 5.701 | d19 | air |  |
| 20 | 11.500 | 2 | 1.49700 / 81.54 | element 10 |
| 21 | -115.635 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 | prism, filter or cover glass |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 | prism, filter or cover glass |
| 25 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.49688E-05 | -1.66327E-07 | -1.53468E-09 | 1.83307E-10 |
| 5 | 0 | -4.43998E-05 | 6.79485E-07 | -8.1212E-09 | -1.64936E-10 |
| 6 | 0 | 6.4555E-05 | 9.91432E-07 | -1.73289E-08 | -3.66996E-11 |
| 7 | 0 | 1.32656E-04 | -1.01545E-06 | 1.97526E-08 | -6.8632E-10 |
| 12 | 0 | -3.42007E-04 | -4.57563E-06 | -3.60841E-07 | 0 |
| 15 | 0 | -3.91152E-04 | -6.95999E-07 | 1.50407E-07 | -5.07404E-09 |
| 16 | 0 | 3.61646E-04 | -3.02044E-06 | 3.29434E-07 | -7.68518E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.37 | mm | 0.0123 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 48.65 deg, position 1 | 4.2 | mm | 0.084 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 9.38 | mm | 0.0375 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37 | mm | 0.0196 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.04 deg, position 2 | 4.2 | mm | 0.084 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 20.45 | mm | 0.0818 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.37 | mm | 0.017 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.15 deg, position 3 | 4.2 | mm | 0.084 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
