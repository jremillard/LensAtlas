# Zoom lens, 12 elements, 28.84 to 67.9 mm, f/4.12

- lens: US9042030B2/embodiment-1
- source: US9042030B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 67.9
- f_number: 4.12
- half_field_deg: 37.05 to 16.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 12
elements and 8 aspheric surfaces. The focal length is 28.84 to 67.9 mm at f/4.12, with a half field
of 37.05 to 16.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 37.05 | 0.8 | 18.4 | 5.49 | 6.45 | 22.832807 |
| 2 | 47.06 | 4.11 | 23.46 | 17.06 | 7.98 | 3.87 | 8.07 | 30.422792 |
| 3 | 67.9 | 4.12 | 16.72 | 26.56 | 2.02 | 2 | 9.94 | 39.243435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.81 | 1.9 | 1.8467 / 23.78 | element 1 |
| 2 | 39.45 | 9.57 | 1.618 / 63.39 | element 2 |
| 3 | 249.93 | d3 | air |  |
| 4 | 83.65 | 1.2 | 1.882 / 37.22 | element 3, asphere |
| 5 | 15.43 | 8.07 | air | asphere |
| 6 | -96.09 | 0.8 | 1.8042 / 46.5 | element 4 |
| 7 | 81.38 | 0.5 | air |  |
| 8 | 34.38 | 3.8 | 1.9229 / 20.88 | element 5 |
| 9 | 2001.28 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 22.44 | 1.93 | 1.882 / 37.22 | element 6, asphere |
| 12 | 39.42 | 2.54 | air |  |
| 13 | 112.89 | 1.85 | 1.6188 / 63.85 | element 7 |
| 14 | -84.01 | 5.27 | air | asphere |
| 15 | -34.03 | 0.9 | 1.7552 / 27.53 | element 8 |
| 16 | 16.8 | 5.29 | 1.497 / 81.61 | element 9 |
| 17 | -34.01 | 3.34 | air |  |
| 18 | 38.67 | 6 | 1.7308 / 40.5 | element 10, asphere |
| 19 | -28.5 | d19 | air | asphere |
| 20 | 86.47 | 0.8 | 1.6935 / 53.2 | element 11, asphere |
| 21 | 23.23 | d21 | air | asphere |
| 22 | -75.65 | 2 | 1.5168 / 64.2 | element 12 |
| 23 | -1017.71 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -10 | -7.87474E-07 | -1.64263E-09 | -1.54101E-11 | 5.95661E-14 |
| 5 | 0 | -9.12898E-06 | -3.02098E-08 | -1.066E-10 | -1.22398E-12 |
| 11 | 0 | -3.59523E-06 | -2.02675E-08 | 3.33129E-10 | -1.3205E-12 |
| 14 | 0 | 4.19351E-06 | -4.65184E-08 | 9.8122E-10 | -4.61583E-12 |
| 18 | 0 | -1.61327E-05 | 2.98297E-08 | -4.27852E-10 | -2.47093E-13 |
| 19 | 0 | 2.40463E-06 | 5.51724E-08 | -9.98563E-10 | 1.9381E-12 |
| 20 | 0 | -6.221E-06 | 1.80231E-07 | -3.82331E-09 | 1.80306E-11 |
| 21 | 0 | -4.39363E-06 | 9.30265E-08 | -2.99061E-09 | 1.49891E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 22.78 | mm | 0.0911 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 47.06 | mm | 0.188 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.43 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.35 | mm | 0.157 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
