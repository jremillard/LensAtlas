# Zoom lens, 8 elements, 2.5 to 8 mm, f/1.29 to 1.94

- lens: US8928794B2/table-4
- source: US8928794B2
- example: TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.5 to 8
- f_number: 1.29 to 1.94
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with the same". It has 8 elements and 4 aspheric surfaces. The focal length is 2.5 to 8 mm at f/1.29
to 1.94. The table gives 3 positions.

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

| position | focal length | F-number | d6 | d7 | d11 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.5 | 1.29 | 28.78 | 8.64 | 0.5 | 2.2 | 2.92 | 1.12192 |
| 2 | 4.59 | 1.48 | 9.73 | 5.81 | 0.51 | 3.36 | 4.59 | 1.0706 |
| 3 | 8 | 1.94 | 1.88 | 1.7 | 0.98 | 4.1 | 7.48 | 1.1243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 225.791 | 1.6 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 9.611 | 7.07 | air | asphere |
| 3 | -52.9 | 0.9 | 1.80610 / 40.9 | element 2 |
| 4 | 34.341 | 1 | air |  |
| 5 | 32.005 | 2.14 | 2.10205 / 16.8 | element 3 |
| 6 | 847.476 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 14.624 | 2.35 | 1.85135 / 40.1 | element 4, asphere |
| 9 | 31.13 | 0.15 | air | asphere |
| 10 | 13.14 | 3.65 | 1.59282 / 68.6 | element 5 |
| 11 | -39.402 | d11 | air |  |
| 12 | 13.37 | 1.81 | 1.88300 / 40.8 | element 6 |
| 13 | 46.167 | 0.2 | air |  |
| 14 | 17.065 | 0.6 | 1.95906 / 17.5 | element 7 |
| 15 | 5.721 | d15 | air |  |
| 16 | 12.494 | 1.91 | 1.75700 / 47.8 | element 8 |
| 17 | -149.845 | d17 | air |  |
| 18 | infinity | 2 | 1.52000 / 61.4 | prism, filter or cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.05652 | 8.64783E-06 | -6.72559E-09 | 0 | 0 |
| 2 | -0.203156 | -2.12998E-05 | 0 | 0 | 0 |
| 8 | -2.77376 | -4.74001E-05 | -2.2448E-06 | 2.51231E-10 | -1.92669E-10 |
| 9 | 0 | -3.2462E-05 | -2.04908E-06 | -4.88872E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.5 | mm | 0.01 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 4.59 | mm | 0.0184 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 8 | mm | 0.032 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table ends with a glass. A plane surface behind it is added.
- The table prints the half angles 76.0, 26.3 and 15.1 degrees with an image height of 3.00. In
  positions 2 and 3 traced rays reach only 2.1 mm at these angles, 0.7 of the image height; 3.00 mm
  needs 37.6 and 21.6 degrees. So the field is given as image height.
