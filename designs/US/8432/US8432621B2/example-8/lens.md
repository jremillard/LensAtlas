# Zoom lens, 15 elements, 14.188 to 146.527 mm, f/4.081 to 5.772

- lens: US8432621B2/example-8
- source: US8432621B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.188 to 146.527
- f_number: 4.081 to 5.772
- half_field_deg: 40.617 to 4.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 8 aspheric surfaces. The focal length
is 14.188 to 146.527 mm at f/4.081 to 5.772, with a half field of 40.617 to 4.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.188 | 4.081 | 40.617 | 0.600 | 3.029 | 11.864 | 6.7347 | 4.855 | 12.817 |
| 2 | 46.281 | 5.624 | 13.477 | 21.034 | 2.912 | 7.062 | 0.8467 | 2.146 | 34.366 |
| 3 | 146.527 | 5.772 | 4.29 | 43.881 | 6.323 | 1.172 | 0.7987 | 1.521 | 45.483 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 72.4565 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.1185 | 0.3 | air |  |
| 3 | 40.9224 | 6.1848 | 1.497 / 81.54 | element 2 |
| 4 | 320.4688 | 0.15 | air |  |
| 5 | 48.8237 | 4.9113 | 1.618 / 63.33 | element 3 |
| 6 | 291.729 | d6 | air |  |
| 7 | -646.5767 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.676 | 5.49 | air | asphere |
| 9 | -36.7175 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 52.4486 | 0.15 | air |  |
| 11 | 24.247 | 3.5558 | 1.80518 / 25.42 | element 6 |
| 12 | -34.2058 | d12 | air |  |
| 13 | -17.7415 | 1.5854 | 1.68893 / 31.07 | element 7, asphere |
| 14 | -10.2856 | 0.8532 | 1.72916 / 54.68 | element 8, asphere |
| 15 | -1373.0337 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 24.6873 | 2.4399 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -368.8963 | 0.15 | air | asphere |
| 19 | 30.253 | 3.146 | 1.618 / 63.33 | element 10 |
| 20 | -23.0699 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 438.5839 | d21 | air |  |
| 22 | 23.4072 | 9.1342 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.6241 | 5.38 | air | asphere |
| 24 | -34.6912 | 4.2304 | 1.53172 / 48.84 | element 13 |
| 25 | -15.1642 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -386.4639 | 3.1186 | 1.69895 / 30.13 | element 15 |
| 27 | -78.0172 | d27 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.7450 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2957.111 | 2.74897E-05 | -2.31031E-07 | 7.95684E-10 | 0 |
| 8 | -0.644 | 5.22147E-05 | 5.1031E-08 | -1.57179E-09 | 0 |
| 13 | 0 | 4.88971E-06 | -1.14353E-07 | 0 | 0 |
| 14 | 0 | -5.60472E-05 | 2.18529E-06 | 0 | 0 |
| 17 | -1.257 | 4.80756E-06 | -2.60055E-07 | 3.00456E-09 | -1.02819E-10 |
| 18 | -2195.35 | 5.38982E-06 | -2.15912E-07 | 3.2875E-09 | -1.09911E-10 |
| 22 | 1.755 | 1.54149E-05 | 3.03258E-07 | 1.72256E-09 | -2.02999E-12 |
| 23 | -0.358 | 1.01498E-04 | 6.06222E-07 | -2.38187E-11 | 7.96386E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.188 | mm | 0.0568 | printed | Example 8 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7450 | mm | 0.02 | printed | Example 8 in text.md |
| f_2 | focal length | position 2 | 46.281 | mm | 0.185 | printed | Example 8 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7450 | mm | 0.02 | printed | Example 8 in text.md |
| f_3 | focal length | position 3 | 146.527 | mm | 0.586 | printed | Example 8 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7450 | mm | 0.02 | printed | Example 8 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, full field | 11.15 | mm | 0.15 | printed | Example 8 in text.md |
| ih_3 | image height of the chief ray, magnitude | position 3, full field | 11.15 | mm | 0.15 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 1 the printed angle gives an image height of about 10.1 mm and not the printed 11.15
  mm: the distortion of about -15 % is left to electronic correction.
- The space behind the stop (surface 16) is called variable, but the table gives only its first
  value. The values 0.8467 and 0.7987 of positions 2 and 3 come from the printed total length and
  back focus; with them the focal length of all three positions is right within 0.03 % and the image
  stays in place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
