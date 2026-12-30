# Zoom lens, 12 elements, 4.5 to 135 mm, f/3.43 to 10

- lens: US9453990B2/example-3
- source: US9453990B2
- example: Example 3, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.5 to 135
- f_number: 3.43 to 10
- half_field_deg: 36.53 to 1.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.5 to 135 mm at f/3.43
to 10, with a half field of 36.53 to 1.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.5 | 3.43 | 36.53 | 0.78 | 16.91 | 0.27 | 3.37 | 8.14 |
| 2 | 15.34 | 5 | 14.18 | 11 | 6.89 | 10.52 | 2.13 | 10.78 |
| 3 | 135 | 10 | 1.64 | 25.56 | 0.45 | 24.3 | 10.15 | 0.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.822 | 0.8 | 2.00500 / 20.0 | element 1 |
| 2 | 27.305 | 3.2 | 1.43875 / 94.9 | element 2 |
| 3 | -220.194 | 0.1 | air |  |
| 4 | 26.741 | 2 | 1.71300 / 53.9 | element 3 |
| 5 | 82.743 | d5 | air |  |
| 6 | 1721.190 | 0.42 | 1.88300 / 40.8 | element 4 |
| 7 | 5.466 | 2.72 | air |  |
| 8 | -17.118 | 0.4 | 1.80400 / 46.6 | element 5 |
| 9 | 24.863 | 0.1 | air |  |
| 10 | 11.355 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 78.184 | d11 | air |  |
| 12 | 9.826 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -15.564 | 1.65 | air | asphere |
| 14 | infinity | 0.75 | air | stop |
| 15 | 18.450 | 0.5 | 2.00500 / 20.0 | element 8 |
| 16 | 8.761 | 0.28 | air |  |
| 17 | -24.269 | 1.2 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -10.419 | d18 | air | asphere |
| 19 | -44.235 | 0.4 | 1.88300 / 40.8 | element 10 |
| 20 | 69.553 | d20 | air |  |
| 21 | 19.603 | 2.3 | 1.77250 / 49.6 | element 11 |
| 22 | -20.853 | 0.5 | 1.95906 / 17.5 | element 12 |
| 23 | -27.059 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 | prism, filter or cover glass |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0.59283 | -6.07357E-04 | 3.01234E-05 | -8.11948E-06 | 8.97946E-07 |
| 13 | 0 | 2.36075E-04 | 4.87042E-05 | -1.0279E-05 | 1.1815E-06 |
| 17 | 0 | 3.52407E-03 | 1.70302E-04 | -5.34955E-06 | 2.53149E-06 |
| 18 | -15.5415 | 8.77478E-04 | 2.44808E-04 | -9.73989E-06 | 2.8783E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.5 | mm | 0.018 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.33 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.34 | mm | 0.0614 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.33 | mm | 0.00767 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14.18 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 135 | mm | 0.54 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.33 | mm | 0.0745 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.64 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
