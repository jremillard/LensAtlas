# Zoom lens, 14 elements, 12.03 to 23.66 mm, f/4 to 5.6

- lens: US8982476B2/example-2
- source: US8982476B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.03 to 23.66
- f_number: 4 to 5.6
- half_field_deg: 48.63 to 30
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 14 elements and 2 aspheric surfaces. The focal length is 12.03 to 23.66 mm at f/4
to 5.6, with a half field of 48.63 to 30 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d22 | d24 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 12.03 | 4 | 48.63 | 18.54 | 1.49 | 9.38 | 10.99 |
| 2 | 17 | 4.69 | 38.78 | 9.7 | 1.44 | 9.43 | 17.95 |
| 3 | 23.66 | 5.6 | 30 | 3.5 | 1.64 | 9.22 | 26.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.756 | 1.5 | 1.883 / 40.8 | element 1 |
| 2 | 13.493 | 3.34 | air |  |
| 3 | 15.534 | 1.8 | 1.58313 / 59.4 | element 2 |
| 4 | 7.468 | 9.77 | air | asphere |
| 5 | -31.87 | 1.2 | 1.58913 / 61.1 | element 3 |
| 6 | 33.804 | 0.15 | air |  |
| 7 | 23.445 | 3.93 | 1.738 / 32.3 | element 4 |
| 8 | -102.949 | d8 | air |  |
| 9 | -88.715 | 1.43 | 1.7725 / 49.6 | element 5 |
| 10 | -34.817 | 3.57 | air |  |
| 11 | infinity | 1.91 | air | stop |
| 12 | 16.496 | 4.12 | 1.59551 / 39.2 | element 6 |
| 13 | -12.959 | 0.8 | 1.834 / 37.2 | element 7 |
| 14 | 24.029 | 1.59 | air |  |
| 15 | 14.291 | 4.62 | 1.497 / 81.5 | element 8 |
| 16 | -24.473 | 0.15 | air |  |
| 17 | 35.328 | 0.8 | 1.883 / 40.8 | element 9 |
| 18 | 10.947 | 3.83 | 1.56384 / 60.7 | element 10 |
| 19 | -48.946 | 0.13 | air |  |
| 20 | 63.696 | 5.4 | 1.60342 / 38 | element 11 |
| 21 | -8.216 | 0.8 | 1.883 / 40.8 | element 12 |
| 22 | -46.523 | d22 | air |  |
| 23 | 29.911 | 0.7 | 1.91082 / 35.3 | element 13 |
| 24 | 16.324 | d24 | air |  |
| 25 | 62.139 | 2.85 | 1.58313 / 59.4 | element 14 |
| 26 | 93.393 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.95172 | 1.2862E-04 | 2.0642E-07 | 7.948E-09 | -3.1156E-11 |
| 26 | 0 | -2.3175E-06 | -8.8498E-08 | 6.6362E-10 | -2.5916E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.03 | mm | 0.0481 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.99 | mm | 0.044 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.95 | mm | 0.0718 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.66 | mm | 0.0946 | printed | lens table of Example 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 26.98 | mm | 0.108 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
