# Zoom lens, 11 elements, 5.15 to 98 mm, f/3.63 to 7.07

- lens: US9453990B2/example-4
- source: US9453990B2
- example: Example 4, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 98
- f_number: 3.63 to 7.07
- half_field_deg: 33.51 to 2.26
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 5.15 to 98 mm at f/3.63
to 7.07, with a half field of 33.51 to 2.26 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 3.63 | 33.51 | 0.7 | 21.06 | 10.15 | 3.05 |
| 2 | 26.33 | 4.61 | 8.37 | 18.94 | 3.51 | 9.39 | 13.79 |
| 3 | 98 | 7.07 | 2.26 | 29.03 | 1.05 | 31.4 | 1.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.445 | 1 | 1.90798 / 25.6 | element 1 |
| 2 | 24.370 | 2.9 | 1.49700 / 81.5 | element 2 |
| 3 | 110.188 | 0.2 | air |  |
| 4 | 28.919 | 2.3 | 1.69680 / 55.5 | element 3 |
| 5 | 128.011 | d5 | air |  |
| 6 | -208.104 | 0.65 | 1.80400 / 46.6 | element 4 |
| 7 | 6.853 | 3.75 | air |  |
| 8 | -16.320 | 0.5 | 1.69680 / 55.5 | element 5 |
| 9 | 52.484 | 0.2 | air |  |
| 10 | 16.058 | 1.25 | 1.95906 / 17.5 | element 6 |
| 11 | 53.416 | d11 | air |  |
| 12 | infinity | 1.02 | air | stop |
| 13 | 6.797 | 2.2 | 1.55332 / 71.7 | element 7, asphere |
| 14 | -28.714 | 0.62 | air | asphere |
| 15 | 8.404 | 0.7 | 1.90798 / 25.6 | element 8 |
| 16 | 5.333 | 0.38 | air |  |
| 17 | 9.268 | 1.4 | 1.48749 / 70.2 | element 9 |
| 18 | 11.609 | d18 | air |  |
| 19 | 16.435 | 2.2 | 1.77250 / 49.6 | element 10 |
| 20 | -20.764 | 0.5 | 1.84666 / 23.9 | element 11 |
| 21 | 317.434 | d21 | air |  |
| 22 | infinity | 0.6 | 1.51633 / 64.1 | prism, filter or cover glass |
| 23 | infinity | 1.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.212221 | -2.03046E-04 | 3.68336E-06 | -2.91033E-07 | -1.14353E-09 |
| 14 | 40.1631 | 3.84141E-04 | 9.38372E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.85 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 26.33 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.85 | mm | 0.0132 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.37 deg, position 2 | 3.88 | mm | 0.081 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.85 | mm | 0.049 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.26 deg, position 3 | 3.88 | mm | 0.0806 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
