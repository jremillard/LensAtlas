# Zoom lens, 12 elements, 4.38 to 148.44 mm, f/2.84 to 5.02

- lens: US8228620B2/embodiment-4
- source: US8228620B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 148.44
- f_number: 2.84 to 5.02
- half_field_deg: 43.35 to 1.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and image pickup
device". It has 12 elements and 6 aspheric surfaces. The focal length is 4.38 to 148.44 mm at f/2.84
to 5.02, with a half field of 43.35 to 1.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d18 | d21 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.38 | 2.84 | 43.35 | 0.75 | 40.635 | 3.942 | 6.681 | 7.585 | 2.08057 |
| 2 | 22.1 | 3.67 | 9.835 | 28.037 | 11.28 | 9.34 | 7.368 | 15.12 | 2.025662 |
| 3 | 148.44 | 5.02 | 1.46 | 49.136 | 1.15 | 16.027 | 17.893 | 6.12 | 1.992784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.833 | 1.4 | 1.91082 / 35.25 | element 1 |
| 2 | 42.338 | 6.186 | 1.497 / 81.61 | element 2 |
| 3 | -249.504 | 0.1 | air |  |
| 4 | 38.969 | 4.734 | 1.59282 / 68.63 | element 3 |
| 5 | 217.347 | d5 | air |  |
| 6 | infinity | 1 | 1.88072 / 37.3 | element 4, asphere |
| 7 | 8.757 | 4.704 | air | asphere |
| 8 | -20.461 | 0.435 | 1.90366 / 31.32 | element 5 |
| 9 | 15.722 | 3.917 | 2.00178 / 19.32 | element 6 |
| 10 | -41.96 | d10 | air | asphere |
| 11 | infinity | 1.2 | air | stop |
| 12 | 10.082 | 3.302 | 1.76802 / 49.24 | element 7, asphere |
| 13 | 44.087 | 0.611 | 1.8061 / 33.27 | element 8 |
| 14 | 9.756 | 0.464 | air |  |
| 15 | 19.783 | 2.452 | 1.59282 / 68.63 | element 9 |
| 16 | -24.126 | d16 | air |  |
| 17 | -65.364 | 1 | 1.688935 / 31.16 | element 10, asphere |
| 18 | 91.707 | d18 | air |  |
| 19 | 17.708 | 2.95 | 1.58313 / 59.46 | element 11, asphere |
| 20 | -11.595 | 0.7 | 1.90366 / 31.32 | element 12 |
| 21 | -26.642 | d21 | air |  |
| 22 | infinity | 0.43 | 1.516798 / 64.19 |  |
| 23 | infinity | 1 | 1.55232 / 63.4 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.7853E-04 | -3.3354E-06 | 2.5327E-08 | -7.4264E-11 |
| 7 | 0 | 1.9613E-04 | -5.9267E-07 | 2.3956E-08 | -7.5958E-10 |
| 10 | 0 | -2.3794E-05 | -6.683E-07 | 5.9809E-09 | 0 |
| 12 | -0.46867 | -3.0276E-06 | 1.2088E-07 | 2.9761E-09 | 0 |
| 17 | 0 | -5.104E-07 | 1.0504E-06 | -2.8375E-08 | 0 |
| 19 | 0 | -1.0204E-05 | -3.1304E-07 | 1.1441E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.1 | mm | 0.0884 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 148.44 | mm | 0.594 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.087 | mm | 0.00835 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.065 | mm | 0.0111 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.072 | mm | 0.0742 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: A6 of surface 10 is -6.683E-07, the patent text has 6.683E-07. With the
  printed sign the tele position is blurred even on the axis and all positions towards the edge;
  with the minus sign the lens is sharp over the field at every position.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 2.02566),
  `bf_3` (calculated 1.99278). The calculated focus lies 0.04 and 0.08 mm closer to the lens at
  focal lengths of 22 and 148 mm; the indices and radii of the patent are rounded.
