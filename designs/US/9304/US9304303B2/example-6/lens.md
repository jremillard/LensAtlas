# Zoom lens, 13 elements, 4.12 to 140.45 mm, f/3.2 to 5.9

- lens: US9304303B2/example-6
- source: US9304303B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 140.45
- f_number: 3.2 to 5.9
- half_field_deg: 44.15 to 1.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by KONICA MINOLTA, INC. from the patent "Zoom lens system, imaging optical device, and
digital apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 4.12 to 140.45
mm at f/3.2 to 5.9, with a half field of 44.15 to 1.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 3.2 | 44.15 | 0.874 | 38.344 | 6.423 | 4.955 | 2.488901 |
| 2 | 24.04 | 5.04 | 9.45 | 24.165 | 11.729 | 7.89 | 20.962 | 2.518766 |
| 3 | 140.45 | 5.9 | 1.65 | 43.777 | 1.885 | 15.394 | 25.541 | 2.463071 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.426 | 1.4 | 1.91082 / 35.25 | element 1 |
| 2 | 36.066 | 5.098 | 1.497 / 81.61 | element 2 |
| 3 | -401.64 | 0.1 | air |  |
| 4 | 34.378 | 4.022 | 1.618 / 63.39 | element 3 |
| 5 | 182.645 | d5 | air |  |
| 6 | -1503.646 | 0.6 | 1.91082 / 35.25 | element 4 |
| 7 | 8.648 | 5.251 | air |  |
| 8 | -17.493 | 0.758 | 1.883 / 40.8 | element 5 |
| 9 | 15.22 | 2.695 | 2.00272 / 19.32 | element 6 |
| 10 | -54.429 | d10 | air | asphere |
| 11 | infinity | 1.15 | air | stop |
| 12 | 9.913 | 3.106 | 1.7433 / 49.33 | element 7, asphere |
| 13 | -24.512 | 4.828 | 1.834 / 37.34 | element 8 |
| 14 | 6.745 | 2.51 | 1.618 / 63.39 | element 9 |
| 15 | 60.554 | 0.978 | air |  |
| 16 | 151.766 | 1.2 | 1.53048 / 55.72 | element 10, asphere |
| 17 | -61.989 | d17 | air | asphere |
| 18 | 13.14 | 2.442 | 1.57098 / 50.8 | element 11 |
| 19 | -44.897 | 0.6 | 1.90366 / 31.32 | element 12 |
| 20 | 45.408 | d20 | air |  |
| 21 | 305.301 | 1.79 | 1.53048 / 55.72 | element 13, asphere |
| 22 | -83.66 | 0.6 | air | asphere |
| 23 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.8722625E-05 | 7.0295837E-08 | -6.8877967E-09 | 1.1192367E-10 |
| 12 | 0.0192 | -4.4021749E-05 | 1.6475507E-07 | -1.3614245E-08 | 2.5768729E-10 |
| 16 | 0 | -3.4297128E-06 | -6.7008329E-06 | 8.5895252E-08 | -3.6761721E-09 |
| 17 | 0 | 2.0347612E-04 | -3.2120885E-06 | 3.5029997E-08 | 0 |
| 21 | 0 | -3.0346265E-03 | 2.8884789E-04 | -1.781672E-05 | 3.7760197E-07 |
| 22 | 0 | -4.2305201E-03 | 3.9623056E-04 | -2.1495071E-05 | 4.1555649E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.48 | mm | 0.00992 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 24.04 | mm | 0.0962 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.52 | mm | 0.012 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 140.45 | mm | 0.562 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.46 | mm | 0.0702 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
