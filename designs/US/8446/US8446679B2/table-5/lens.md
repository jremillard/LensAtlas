# Zoom lens, 8 elements, 18.6 to 53 mm, f/3.6 to 6.7

- lens: US8446679B2/table-5
- source: US8446679B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 53
- f_number: 3.6 to 6.7
- half_field_deg: 43 to 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
using the same". It has 8 elements and 5 aspheric surfaces. The focal length is 18.6 to 53 mm at
f/3.6 to 6.7, with a half field of 43 to 15.1 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 43 | 16.07 | 5.746 | 2.178 | 4.002218 |
| 2 | 28.01 | 4.8 | 28.3 | 9.971 | 3.401 | 11.96 | 4.003028 |
| 3 | 53 | 6.7 | 15.1 | 2 | 1.394 | 33.728 | 4.009106 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -617.73 | 1.2 | 1.618 / 63.4 | element 1 |
| 2 | 13.287 | 3.3 | air |  |
| 3 | 16.041 | 2.2 | 1.84666 / 23.8 | element 2 |
| 4 | 23.384 | d4 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 13.168 | 4.6 | 1.497 / 81.6 | element 3 |
| 7 | -13.157 | 1.1 | 1.90366 / 31.3 | element 4 |
| 8 | -42.053 | 1.771 | air |  |
| 9 | -113.546 | 4.46 | 1.59201 / 67 | element 5, asphere |
| 10 | -12.046 | d10 | air | asphere |
| 11 | 176.416 | 1.5 | 1.52538 / 56.3 | element 6, asphere |
| 12 | 20.741 | 1.61 | air |  |
| 13 | -79.945 | 2.36 | 1.60641 / 27.2 | element 7, asphere |
| 14 | -29.955 | 3.83 | air | asphere |
| 15 | -8.993 | 1.2 | 1.58913 / 61.2 | element 8 |
| 16 | -21.985 | d16 | air |  |
| 17 | infinity | 2 | 1.51633 / 64.1 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -1.929E-04 | -9.473E-07 | 0 |
| 10 | 0 | 1.392E-05 | -3.276E-07 | 0 |
| 11 | 0 | 2.739E-05 | 1.642E-07 | 0 |
| 13 | 0 | 4.397E-05 | 1.392E-06 | 6.448E-09 |
| 14 | 0 | -2.479E-05 | 7.396E-07 | 1.127E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.0 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.01 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.3 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 53 | mm | 0.212 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 4 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 15.1 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
