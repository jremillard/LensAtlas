# Zoom lens, 13 elements, 1 to 3.62 mm, f/4.64 to 6.49

- lens: US8837056B2/example-1
- source: US8837056B2
- example: Working Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 3.62
- f_number: 4.64 to 6.49
- half_field_deg: 13.95 to 3.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 13 elements
and 4 aspheric surfaces. The focal length is 1 to 3.62 mm at f/4.64 to 6.49, with a half field of
13.95 to 3.92 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 4.64 | 13.95 | 0.321 | 0.307 | 0.2 | 0.115 | 0.320669 |
| 2 | 1.91 | 5.4 | 7.43 | 0.605 | 0.143 | 0.192 | 0.122 | 0.507518 |
| 3 | 3.62 | 6.49 | 3.92 | 0.793 | 0.027 | 0.258 | 0.057 | 0.921839 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.677 | 0.027 | 1.9108 / 35.25 | element 1 |
| 2 | 0.94 | 0.11 | 1.497 / 81.61 | element 2 |
| 3 | -1.868 | 0.004 | air |  |
| 4 | 0.888 | 0.043 | 1.4875 / 70.44 | element 3 |
| 5 | 1.359 | d5 | air |  |
| 6 | -3.649 | 0.02 | 1.8061 / 40.73 | element 4 |
| 7 | 0.22 | 0.06 | 1.8467 / 23.78 | element 5 |
| 8 | 0.965 | 0.03 | air |  |
| 9 | -0.619 | 0.016 | 1.9108 / 35.25 | element 6 |
| 10 | 7.532 | d10 | air |  |
| 11 | infinity | 0.018 | air | stop |
| 12 | 1.137 | 0.041 | 1.9108 / 35.25 | element 7 |
| 13 | -1.033 | 0.005 | air |  |
| 14 | 0.492 | 0.057 | 1.497 / 81.61 | element 8 |
| 15 | -0.619 | 0.015 | 1.8467 / 23.78 | element 9 |
| 16 | 2.535 | d16 | air |  |
| 17 | 0.913 | 0.043 | 1.4971 / 81.56 | element 10, asphere |
| 18 | -0.779 | d18 | air | asphere |
| 19 | -1.183 | 0.016 | 1.592 / 67.02 | element 11, asphere |
| 20 | 0.456 | 0.294 | air | asphere |
| 21 | 0.496 | 0.111 | 1.6034 / 38.01 | element 12 |
| 22 | -0.468 | 0.018 | 1.8348 / 42.72 | element 13 |
| 23 | 1.826 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -1 | -7.41237E-01 | -3.10429E+01 | 1.32468E+04 | 8.96268E+03 |
| 18 | -1 | 2.12773E+00 | 9.44297E+01 | 4.03824E+03 | 2.78726E+05 |
| 19 | -1 | 4.32488E+01 | -2.6048E+03 | 5.69705E+04 | 2.78726E+05 |
| 20 | -1 | 4.4336E+01 | -2.77038E+03 | 7.06497E+04 | -2.78726E+05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.32 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.91 | mm | 0.00764 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.507 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 3.62 | mm | 0.0145 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.929 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_3`
  (calculated 0.921839). The patent means something else, or the number was misread.
