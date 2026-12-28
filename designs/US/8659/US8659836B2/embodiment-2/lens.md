# Zoom lens, 9 elements, 14.49 to 40.53 mm, f/3.64 to 5.82

- lens: US8659836B2/embodiment-2
- source: US8659836B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.49 to 40.53
- f_number: 3.64 to 5.82
- half_field_deg: 40.64 to 14.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 9 elements and 10 aspheric surfaces. The focal length is 14.49
to 40.53 mm at f/3.64 to 5.82, with a half field of 40.64 to 14.97 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 14.4901 | 3.64076 | 40.6357 | 15.912 | 3.2454 | 5.8772 | 14.199361 |
| 2 | 24.2341 | 5.30527 | 24.5316 | 6.4096 | 7.488 | 7.2771 | 14.199328 |
| 3 | 40.5302 | 5.82452 | 14.9669 | 0.6 | 14.3989 | 8.8806 | 14.198705 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.944 | 0.8 | 1.854 / 40.4 | element 1, asphere |
| 2 | 9.1866 | 5.457 | air | asphere |
| 3 | -16.5656 | 0.6 | 1.587 / 59.6 | element 2, asphere |
| 4 | 77.7732 | 0.2 | air | asphere |
| 5 | 18.2066 | 1.1876 | 2.00272 / 19.3 | element 3 |
| 6 | 27.7081 | d6 | air |  |
| 7 | 11.6323 | 1.8726 | 1.7555 / 45.6 | element 4, asphere |
| 8 | 109.1373 | 1.1108 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 20.7438 | 0.4 | 1.90366 / 31.3 | element 5 |
| 11 | 7.4926 | 2.9176 | 1.497 / 81.6 | element 6 |
| 12 | -28.9866 | 0.5 | air |  |
| 13 | 29.3626 | 1.3 | 1.56732 / 42.8 | element 7 |
| 14 | -117.0741 | d14 | air |  |
| 15 | 39.8674 | 0.4 | 1.81 / 41 | element 8, asphere |
| 16 | 9.102 | d16 | air | asphere |
| 17 | 62.2722 | 3.5897 | 1.7555 / 45.6 | element 9, asphere |
| 18 | -36.3438 | d18 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 6.26882E-07 | 0 | 0 |
| 2 | 0 | -2.47547E-05 | -1.64327E-08 | 1.05474E-08 | 8.38196E-12 |
| 3 | 0 | -1.78469E-05 | 4.41019E-07 | 1.82468E-08 | -1.91455E-10 |
| 4 | 0 | 0 | 1.21046E-06 | 0 | 0 |
| 7 | 0 | -3.67035E-05 | -5.94349E-07 | 2.45494E-08 | -2.33458E-09 |
| 8 | 0 | 5.44152E-05 | -8.15313E-07 | 1.64795E-08 | -2.33158E-09 |
| 15 | 0 | -2.69217E-04 | 1.25948E-08 | -1.18318E-08 | 7.53838E-10 |
| 16 | 0 | -2.56635E-04 | -2.92627E-06 | 0 | 0 |
| 17 | 0 | 4.68375E-05 | -1.22112E-07 | 0 | 0 |
| 18 | 0 | -8.52266E-06 | 3.86937E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.4901 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.6357 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 24.2341 | mm | 0.0969 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 40.5302 | mm | 0.162 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.199 | mm | 0.0568 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
