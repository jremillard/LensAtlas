# Zoom lens, 10 elements, 9.06 to 25.4 mm, f/2.89 to 5.09

- lens: US8503092B2/example-3
- source: US8503092B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 25.4
- f_number: 2.89 to 5.09
- half_field_deg: 44.65 to 18.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method of
manufacturing zoom lens". It has 10 elements and 3 aspheric surfaces. The focal length is 9.06 to
25.4 mm at f/2.89 to 5.09, with a half field of 44.65 to 18.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d17 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9.05996 | 2.89172 | 44.6547 | 15.59672 | 9.13979 | 10.35627 | 0.883775 |
| 2 | 17.69991 | 4.04711 | 25.479 | 0.88573 | 6.57142 | 20.43181 | 0.884017 |
| 3 | 25.40001 | 5.08512 | 18.2879 | 0.76426 | 1.19999 | 29.41144 | 0.884185 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.9468 | 1.5 | 1.8061 / 40.71 | element 1 |
| 2 | 9.3127 | 6.5 | air | asphere |
| 3 | 134.4231 | 1 | 1.729157 / 54.68 | element 2 |
| 4 | 23.1778 | 1.5 | air |  |
| 5 | 19.8394 | 3.3 | 1.805181 / 25.42 | element 3 |
| 6 | 94.1569 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 28.2189 | 0.5 | 1.592014 / 67.02 | element 4, asphere |
| 9 | 8.5125 | 2.7 | 1.618 / 63.33 | element 5 |
| 10 | -30.6475 | 1 | air |  |
| 11 | infinity | 0.8 | air |  |
| 12 | 8.8356 | 2.7 | 1.772499 / 49.6 | element 6 |
| 13 | 156.245 | 1 | 1.800999 / 34.97 | element 7 |
| 14 | 8.1151 | 1.2 | air |  |
| 15 | 127.0139 | 1 | 1.882997 / 40.76 | element 8 |
| 16 | 7.6682 | 2.8 | 1.49782 / 82.52 | element 9 |
| 17 | -14.1568 | d17 | air |  |
| 18 | 50.3497 | 2.7 | 1.603001 / 65.44 | element 10, asphere |
| 19 | -90.3109 | 2.82 | air |  |
| 20 | infinity | 1.59 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | 0.7 | 1.51633 / 64.14 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.503 | 7.9645E-06 | 1.0622E-07 |
| 8 | 0 | -4.7299E-05 | -1.5823E-07 |
| 18 | 0 | 2.0056E-06 | 7.6237E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.05996 | mm | 0.0362 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88358 | mm | 0.006 | printed | lens table of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 44.6547 deg, position 1 | 8.35 | mm | 0.167 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 17.69991 | mm | 0.0708 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88353 | mm | 0.00885 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 25.40001 | mm | 0.102 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.88332 | mm | 0.0127 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
