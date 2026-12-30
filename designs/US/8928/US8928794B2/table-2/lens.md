# Zoom lens, 8 elements, 2.5 to 8.61 mm, f/1.33 to 2

- lens: US8928794B2/table-2
- source: US8928794B2
- example: TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.5 to 8.61
- f_number: 1.33 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.5 to 8.61 mm at
f/1.33 to 2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d7 | d11 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.5 | 1.33 | 26.83 | 8.45 | 0.93 | 3 | 2.94 | 1.09884 |
| 2 | 4.5 | 1.48 | 10.02 | 5.73 | 0.88 | 3.48 | 5.24 | 1.09059 |
| 3 | 8.61 | 2 | 1.88 | 1.7 | 1.46 | 2.73 | 9.44 | 1.09298 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.975 | 1.4 | 1.88300 / 40.8 | element 1 |
| 2 | 9.653 | 7.96 | air |  |
| 3 | -36.745 | 0.8 | 1.62299 / 58.2 | element 2 |
| 4 | 16.123 | 1 | air |  |
| 5 | 18.217 | 2 | 1.95906 / 17.5 | element 3 |
| 6 | 39.536 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 20.976 | 2.35 | 1.85135 / 40.1 | element 4, asphere |
| 9 | -159.5 | 0.15 | air | asphere |
| 10 | 12.833 | 3.65 | 1.59282 / 68.6 | element 5 |
| 11 | -26.956 | d11 | air |  |
| 12 | 17.106 | 1.2 | 1.77250 / 49.6 | element 6 |
| 13 | 25.745 | 0.6 | 1.95906 / 17.5 | element 7 |
| 14 | 6.79 | d14 | air |  |
| 15 | 16.288 | 2.2 | 1.88300 / 40.8 | element 8 |
| 16 | -49.874 | d16 | air |  |
| 17 | infinity | 2 | 1.52000 / 61.4 | prism, filter or cover glass |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | -1.98534 | -1.52588E-04 | -1.91812E-06 | -3.93201E-08 |
| 9 | 0 | -5.66132E-05 | -2.01336E-06 | -1.8426E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5 | mm | 0.01 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 4.5 | mm | 0.018 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 8.61 | mm | 0.0344 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the half angles 75.7, 27.0 and 14.0 degrees with an image height of 3.00. In
  positions 2 and 3 traced rays reach only 2.1 mm at these angles, 0.7 of the image height; 3.00 mm
  needs 38.9 and 20.0 degrees. So the field is given as image height.
