# Zoom lens, 16 elements, 24.73 to 135.84 mm, f/3.56 to 4.09

- lens: US8922699B2/embodiment-1
- source: US8922699B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.73 to 135.84
- f_number: 3.56 to 4.09
- half_field_deg: 30.08 to 5.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 16
elements and 6 aspheric surfaces. The focal length is 24.73 to 135.84 mm at f/3.56 to 4.09, with a
half field of 30.08 to 5.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 24.73 | 3.56 | 30.08 | 1.2 | 25.813 | 0.995 | 13.169 |
| 2 | 57.95 | 3.94 | 12.83 | 14.459 | 12.554 | 5.844 | 8.321 |
| 3 | 135.84 | 4.09 | 5.51 | 24.513 | 2.5 | 4.921 | 9.244 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.6212 | 1.4 | 1.92068 / 24.3 | element 1 |
| 2 | 39.5066 | 8.019 | 1.497 / 81.6 | element 2 |
| 3 | -390.3955 | 0.3 | air |  |
| 4 | 37.1552 | 5.166 | 1.6516 / 58.4 | element 3 |
| 5 | 170.6385 | d5 | air |  |
| 6 | 63.3367 | 1.1 | 1.88202 / 37.2 | element 4, asphere |
| 7 | 14.5368 | 4.63 | air | asphere |
| 8 | -31.4947 | 0.8 | 2.001 / 29.1 | element 5 |
| 9 | 128.0443 | 0.5 | air |  |
| 10 | 31.1609 | 2.569 | 2.10655 / 17.1 | element 6 |
| 11 | -64.6368 | 0.858 | air |  |
| 12 | -24.656 | 0.8 | 1.83481 / 42.7 | element 7 |
| 13 | 81.9313 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 19.9195 | 3.414 | 1.59201 / 67 | element 8, asphere |
| 16 | -422.5284 | 2.5 | air | asphere |
| 17 | 39.2872 | 4.273 | 1.61881 / 63.9 | element 9, asphere |
| 18 | -27.1333 | 0.8 | 1.78472 / 25.7 | element 10 |
| 19 | -54.2666 | 0.5 | air |  |
| 20 | 33.1274 | 0.8 | 1.90366 / 31.3 | element 11 |
| 21 | 12.1275 | 4.274 | 1.51742 / 52.2 | element 12 |
| 22 | -44.2412 | d22 | air |  |
| 23 | 85.3683 | 2.95 | 1.80518 / 25.5 | element 13 |
| 24 | -17.5672 | 0.8 | 1.85135 / 40.1 | element 14 |
| 25 | 18.0949 | d25 | air | asphere |
| 26 | 64.3181 | 4.011 | 1.53172 / 48.8 | element 15 |
| 27 | -25.7154 | 0.6 | air |  |
| 28 | -20.341 | 1.1 | 2.001 / 29.1 | element 16 |
| 29 | -37.7531 | 19.457 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 7.51649E-06 | 1.88189E-08 | -3.35896E-10 | 1.70812E-12 |
| 7 | 0 | 9.34183E-06 | 6.78785E-08 | 0 | 0 |
| 15 | -1.8468 | 1.99795E-05 | 2.64406E-08 | 1.20961E-10 | -9.3543E-14 |
| 16 | 0 | 2.34722E-05 | 2.73665E-08 | 0 | 0 |
| 17 | 0 | -1.08635E-05 | 1.43805E-08 | -1.98631E-10 | 7.77164E-13 |
| 25 | 0 | -1.22922E-05 | -7.24901E-08 | 4.90204E-10 | -6.74339E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.73 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 57.95 | mm | 0.232 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 135.84 | mm | 0.543 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
