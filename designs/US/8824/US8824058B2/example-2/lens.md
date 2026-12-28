# Zoom lens, 8 elements, 3.36 to 8.39 mm, f/1.82 to 3.18

- lens: US8824058B2/example-2
- source: US8824058B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.36 to 8.39
- f_number: 1.82 to 3.18
- half_field_deg: 45.31 to 20.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 8
elements and 4 aspheric surfaces. The focal length is 3.36 to 8.39 mm at f/1.82 to 3.18, with a half
field of 45.31 to 20.58 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d9 | d17 |
|---|---|---|---|---|---|---|
| 1 | 3.36 | 1.82 | 45.31 | 8.77 | 8.58 | 1 |
| 2 | 8.39 | 3.18 | 20.58 | 2.45 | 1.94 | 7.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12 | 0.85 | 1.83481 / 42.7 | element 1 |
| 2 | 7.7547 | 3 | air |  |
| 3 | 333.8853 | 2.4 | 1.53389 / 56 | element 2, asphere |
| 4 | -188.2116 | 2.26 | air | asphere |
| 5 | -111.2925 | 0.7 | 1.883 / 40.8 | element 3 |
| 6 | 5.9612 | 1.45 | air |  |
| 7 | 7.9606 | 1.85 | 1.92286 / 18.9 | element 4 |
| 8 | 15.3951 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 14.879 | 2 | 1.53389 / 56 | element 5, asphere |
| 11 | -27.1649 | 0.47 | air | asphere |
| 12 | 11.7962 | 4.3 | 1.618 / 63.3 | element 6 |
| 13 | -9.3009 | 0.1 | air |  |
| 14 | -72.9131 | 0.7 | 1.84666 / 23.8 | element 7 |
| 15 | 7.0342 | 0.75 | air |  |
| 16 | 18.7928 | 2.2 | 1.58144 / 40.8 | element 8 |
| 17 | -14.1574 | d17 | air |  |
| 18 | infinity | 1.01 | 1.51633 / 64.1 |  |
| 19 | infinity | 6.82 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.84518151E-04 | 9.11020231E-04 | 4.36869407E-05 | -9.99470488E-06 | -4.77789164E-07 | 3.77729589E-08 | 7.69951469E-09 |
| 4 | 0 | -1.34452536E-03 | 1.50433453E-03 | -1.88326554E-05 | -1.02662481E-05 | -1.12222737E-06 | -8.06437604E-08 | 1.03269414E-09 |
| 10 | 0.86689146 | 6.38886087E-04 | -1.72624605E-04 | 1.56425637E-04 | -1.72640984E-05 | -1.1522955E-06 | 4.72324927E-08 | 6.56977631E-08 |
| 11 | -3.34761165 | 8.63959607E-04 | 4.82943361E-04 | 1.17579182E-04 | 1.95121845E-05 | -7.32560718E-06 | 1.36463243E-06 | -6.02693745E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 1.57751409E-09 | -1.53152663E-10 | -1.25879264E-11 | 0 | 0 | 0 | 0 |
| 4 | 1.07327708E-09 | 1.29361362E-10 | 3.43709353E-12 | 0 | 0 | 0 | 0 |
| 10 | -6.88442793E-09 | -2.38022413E-10 | -3.22383884E-11 | 1.02907272E-12 | 5.19740494E-13 | -1.83177171E-13 | -1.74412406E-16 |
| 11 | -3.6157844E-10 | -1.02638686E-10 | -6.75284248E-12 | 3.06525203E-12 | 2.84165637E-12 | -4.24793926E-13 | 5.14814396E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.36 | mm | 0.0134 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 8.39 | mm | 0.0336 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
