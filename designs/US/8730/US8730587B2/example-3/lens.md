# Zoom lens, 13 elements, 4.027 to 45.43 mm, f/1.85 to 2.82

- lens: US8730587B2/example-3
- source: US8730587B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.027 to 45.43
- f_number: 1.85 to 2.82
- half_field_deg: 38.3 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 6 aspheric surfaces. The focal length is 4.027 to 45.43 mm at f/1.85
to 2.82, with a half field of 38.3 to 3.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 13 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.02662 | 1.8491 | 38.3 | 0.7 | 30.787 | 18.23547 | 2.62653 |
| 2 | 13.5127 | 2.2611 | 12.3 | 19.78246 | 11.75238 | 12.37137 | 8.43863 |
| 3 | 45.4303 | 2.8153 | 3.7 | 29.85 | 1.637 | 6.16873 | 14.69327 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.5683 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 37.1184 | 8.8 | 1.497 / 81.61 | element 2 |
| 3 | -1121.9823 | 0.15 | air |  |
| 4 | 33.7332 | 5.2 | 1.72916 / 54.68 | element 3 |
| 5 | 96.3714 | d5 | air |  |
| 6 | 296.013 | 1.1 | 1.72916 / 54.68 | element 4 |
| 7 | 7.4617 | 3.4724 | air |  |
| 8 | 38.0001 | 1.1 | 1.53368 / 55.9 | element 5, asphere |
| 9 | 19.3797 | 2.0528 | air | asphere |
| 10 | -13.4317 | 1 | 1.59282 / 68.63 | element 6 |
| 11 | 39.8641 | 2.2 | 1.94595 / 17.98 | element 7 |
| 12 | -52.1009 | d12 | air |  |
| 13 | infinity | 0.7 | air | stop |
| 14 | 14.209 | 3.2 | 1.53368 / 55.9 | element 8, asphere |
| 15 | -16.1843 | 0.2 | air | asphere |
| 16 | 336.2294 | 0.7 | 1.84666 / 23.78 | element 9 |
| 17 | 21.0247 | d17 | air |  |
| 18 | 21.7948 | 3.4 | 1.744 / 44.78 | element 10 |
| 19 | -29.6145 | 0.15 | air |  |
| 20 | 16.7821 | 3.9 | 1.57099 / 50.8 | element 11 |
| 21 | -16.7735 | 0.7 | 1.80518 / 25.42 | element 12 |
| 22 | 16.8017 | d22 | air |  |
| 23 | -100 | 2 | 1.53368 / 55.9 | element 13, asphere |
| 24 | -14.8007 | 2.2 | air | asphere |
| 25 | infinity | 1 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.3 | air |  |
| 27 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.5313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -4.2787E-04 | 7.8053E-06 | 3.9279E-09 |
| 9 | 0 | -6.1721E-04 | 9.3376E-06 | -3.7342E-08 |
| 14 | 0 | -9.3961E-05 | 1.037E-07 | 0 |
| 15 | 0 | 8.9752E-05 | 0 | 0 |
| 23 | 0 | -4.1583E-04 | 0 | 0 |
| 24 | 0 | 1.2097E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.02662 | mm | 0.0161 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53127 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 38.3 deg, position 1 | 3 | mm | 0.06 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 13.5127 | mm | 0.0541 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53127 | mm | 0.00676 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 45.4303 | mm | 0.182 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53127 | mm | 0.0227 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
