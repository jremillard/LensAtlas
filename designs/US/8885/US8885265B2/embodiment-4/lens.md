# Zoom lens, 6 elements, 5.209 to 19.202 mm, f/3.17 to 6.76

- lens: US8885265B2/embodiment-4
- source: US8885265B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.209 to 19.202
- f_number: 3.17 to 6.76
- half_field_deg: 37.32 to 11.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 6 elements and 5 aspheric surfaces. The focal length is 5.209 to 19.202 mm at f/3.17 to 6.76,
with a half field of 37.32 to 11.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2093 | 3.17326 | 37.3248 | 11.4897 | 3.734 | 2.9596 | 0.423926 |
| 2 | 10.0672 | 4.44961 | 21.515 | 4.3515 | 8.4185 | 2.7266 | 0.400006 |
| 3 | 19.2016 | 6.76467 | 11.5732 | 0.5 | 16.4571 | 3.1365 | 0.325031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.3037 | 0.3 | 1.72916 / 54.7 | element 1 |
| 2 | 5.0082 | 1.6397 | air |  |
| 3 | 7.8293 | 1.2535 | 1.6355 / 23.9 | element 2, asphere |
| 4 | 14.2139 | d4 | air | asphere |
| 5 | infinity | -0.2 | air | stop |
| 6 | 4.4625 | 1.6149 | 1.72916 / 54.7 | element 3 |
| 7 | -6.7055 | 0.5912 | 1.62004 / 36.3 | element 4 |
| 8 | 23.4556 | 0.4172 | air |  |
| 9 | 7.4705 | 0.9925 | 1.6355 / 23.9 | element 5, asphere |
| 10 | 3.7475 | d10 | air |  |
| 11 | 53.1485 | 1.5476 | 1.5431 / 56 | element 6, asphere |
| 12 | -13.5121 | d12 | air | asphere |
| 13 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.89766E-04 | 3.34058E-05 | -1.39655E-05 | 2.10384E-06 | -1.78017E-07 | 7.91973E-09 | -1.39541E-10 |
| 4 | 0 | -7.3665E-04 | -1.39273E-05 | -1.44311E-06 | 5.25714E-08 | 8.19929E-10 | 0 | 0 |
| 9 | 0 | -3.91363E-03 | 7.59386E-05 | -1.61445E-04 | 2.43895E-05 | -2.65327E-07 | 0 | 0 |
| 11 | 0 | 1.92164E-04 | -6.62355E-05 | 9.2645E-06 | -5.49878E-07 | 1.06738E-08 | 0 | 0 |
| 12 | 0 | 6.70155E-04 | -1.53888E-04 | 1.74044E-05 | -9.08975E-07 | 1.66473E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2093 | mm | 0.0208 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42391 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3248 deg, position 1 | 3.485 | mm | 0.0697 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 10.0672 | mm | 0.0403 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.39999 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 19.2016 | mm | 0.0768 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.32499 | mm | 0.0096 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
