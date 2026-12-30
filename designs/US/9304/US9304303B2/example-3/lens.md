# Zoom lens, 19 elements, 4.11 to 155.56 mm, f/3.49 to 5.86

- lens: US9304303B2/example-3
- source: US9304303B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.11 to 155.56
- f_number: 3.49 to 5.86
- half_field_deg: 44.25 to 1.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 19 elements and 7 aspheric surfaces. The focal length is 4.11 to 155.56
mm at f/3.49 to 5.86, with a half field of 44.25 to 1.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d23 | d27 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.11 | 3.49 | 44.25 | 0.6 | 27.558 | 4.306 | 3.62 | 1.963963 |
| 2 | 24.18 | 5.24 | 9.4 | 24.9 | 8.872 | 7.567 | 19.23 | 1.95846 |
| 3 | 155.56 | 5.86 | 1.475 | 44.597 | 0.669 | 15.94 | 26.452 | 1.988683 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.473 | 1.2 | 1.90366 / 31.32 | element 1 |
| 2 | 37.397 | 0.01 | 1.514 / 42.83 | element 2 |
| 3 | 37.397 | 5.238 | 1.497 / 81.61 | element 3 |
| 4 | -275.854 | 0.1 | air |  |
| 5 | 34.764 | 3.933 | 1.62229 / 53.17 | element 4 |
| 6 | 164.571 | d6 | air |  |
| 7 | 51.438 | 0.6 | 1.90366 / 31.32 | element 5 |
| 8 | 8.019 | 4.961 | air |  |
| 9 | -10.587 | 0.5 | 1.83481 / 42.72 | element 6 |
| 10 | 17.404 | 0.01 | 1.514 / 42.83 | element 7 |
| 11 | 17.404 | 1.819 | 1.94595 / 17.98 | element 8 |
| 12 | -24.185 | 0.695 | air |  |
| 13 | -22.894 | 0.8 | 1.6935 / 53.2 | element 9, asphere |
| 14 | -41.473 | d14 | air | asphere |
| 15 | infinity | 1 | air | stop |
| 16 | 9.321 | 3.474 | 1.7433 / 49.33 | element 10, asphere |
| 17 | -15.333 | 0.01 | 1.514 / 42.83 | element 11 |
| 18 | -15.333 | 5.221 | 1.834 / 37.34 | element 12 |
| 19 | 6.18 | 0.01 | 1.514 / 42.83 | element 13 |
| 20 | 6.18 | 2.426 | 1.58913 / 61.25 | element 14 |
| 21 | 82.678 | 0.633 | air |  |
| 22 | 17.586 | 1.909 | 1.58313 / 59.46 | element 15, asphere |
| 23 | 67.777 | d23 | air | asphere |
| 24 | 13.648 | 2.226 | 1.57098 / 50.8 | element 16 |
| 25 | -66.031 | 0.01 | 1.514 / 42.83 | element 17 |
| 26 | -66.031 | 0.624 | 1.90366 / 31.32 | element 18 |
| 27 | 38.024 | d27 | air |  |
| 28 | 22.436 | 1.812 | 1.53048 / 55.72 | element 19, asphere |
| 29 | 47.523 | 1.675 | air | asphere |
| 30 | infinity | 1.1 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 13 | 0 | 2.4145862E-04 | -1.6206578E-05 | 2.942955E-07 | -3.8337456E-09 | 0 | 0 |
| 14 | 0 | 1.8468313E-04 | -1.4191523E-05 | 2.883396E-07 | -3.7574697E-09 | 0 | 0 |
| 16 | 0.0192 | -5.2487646E-05 | 5.6575338E-07 | -8.9428352E-08 | 6.4262282E-09 | -1.9917914E-10 | 1.8959592E-12 |
| 22 | 0 | -1.5637754E-04 | -9.5235497E-06 | -4.3075007E-07 | -2.4257873E-09 | 0 | 0 |
| 23 | 0 | 5.8414553E-05 | -7.0845249E-06 | -5.1658779E-07 | 7.0563911E-09 | 0 | 0 |
| 28 | 0 | -1.0576609E-03 | 6.8848314E-05 | -3.8272657E-06 | 5.6227484E-08 | 0 | 0 |
| 29 | 0 | -1.4576869E-03 | 1.0080345E-04 | -5.5396727E-06 | 9.1297524E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.11 | mm | 0.0164 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.96 | mm | 0.00784 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 24.18 | mm | 0.0967 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.96 | mm | 0.0121 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 155.56 | mm | 0.622 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2 | mm | 0.0778 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
