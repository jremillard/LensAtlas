# Zoom lens, 12 elements, 2.91 to 23.71 mm, f/1.51 to 3.99

- lens: US9696525B2/table-3
- source: US9696525B2
- example: TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.91 to 23.71
- f_number: 1.51 to 3.99
- half_field_deg: 59.4 to 7.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 2.91 to 23.71
mm at f/1.51 to 3.99, with a half field of 59.4 to 7.46 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d10 | d20 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.91 | 1.51 | 59.4 | 1.71 | 41.79 | 1.36 | 1.95 | 3.62253 |
| 2 | 11.57 | 2.4 | 15.3 | 24.84 | 8.44 | 11.6 | 1.91 | 3.62199 |
| 3 | 23.71 | 3.99 | 7.46 | 15.52 | 1.1 | 29.48 | 0.7 | 3.59488 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.293 | 3.9 | 1.63854 / 55.4 | element 1 |
| 2 | 29.828 | d2 | air |  |
| 3 | 26.303 | 0.8 | 2.00100 / 29.1 | element 2 |
| 4 | 9.864 | 6.14 | air |  |
| 5 | 564.528 | 0.7 | 1.88300 / 40.8 | element 3 |
| 6 | 19.687 | 3.65 | air |  |
| 7 | -21.141 | 0.7 | 1.49700 / 81.5 | element 4 |
| 8 | 39.568 | 0.15 | air |  |
| 9 | 28.677 | 3.17 | 1.95906 / 17.5 | element 5 |
| 10 | -245.532 | d10 | air |  |
| 11 | infinity | 0.15 | air | stop |
| 12 | 10.789 | 4.43 | 1.49710 / 81.6 | element 6, asphere |
| 13 | -26.68 | 0.15 | air | asphere |
| 14 | 12.741 | 0.5 | 1.65412 / 39.7 | element 7 |
| 15 | 7.808 | 0.47 | air |  |
| 16 | 7.818 | 1.95 | 1.91082 / 35.3 | element 8 |
| 17 | 12.648 | 0.97 | air |  |
| 18 | 21.413 | 0.45 | 2.00100 / 29.1 | element 9 |
| 19 | 6.194 | 3.77 | 1.49700 / 81.5 | element 10 |
| 20 | -28.064 | d20 | air |  |
| 21 | -9.729 | 3 | 1.69350 / 53.2 | element 11, asphere |
| 22 | -10.45 | d22 | air | asphere |
| 23 | -14.742 | 1.15 | 1.49700 / 81.5 | element 12 |
| 24 | -8.92 | 1 | air |  |
| 25 | infinity | 1.2 | 1.51633 / 64.1 | prism, filter or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -6.61378E-05 | -1.41031E-06 | 3.4082E-08 | -5.71142E-10 |
| 13 | 0 | 9.02773E-05 | -1.134E-06 | 3.03683E-08 | -5.20683E-10 |
| 21 | 0 | 6.40599E-04 | 7.69572E-06 | 2.55381E-07 | -1.66126E-08 |
| 22 | 0 | 8.54693E-04 | 3.92456E-06 | 4.26617E-07 | -1.39766E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.91 | mm | 0.0116 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.57 | mm | 0.0463 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.3 deg, position 2 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.71 | mm | 0.0948 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.46 deg, position 3 | 3.2 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
