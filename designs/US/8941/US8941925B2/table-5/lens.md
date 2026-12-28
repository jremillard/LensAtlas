# Zoom lens, 13 elements, 4.6 to 118.21 mm, f/3.4 to 6.2

- lens: US8941925B2/table-5
- source: US8941925B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 118.21
- f_number: 3.4 to 6.2
- half_field_deg: 40.1 to 2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 13 elements and 8
aspheric surfaces. The focal length is 4.6 to 118.21 mm at f/3.4 to 6.2, with a half field of 40.1
to 2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.4 | 40.1 | 0.5 | 21.477 | 3.652 | 2.971 | 2.5 | 1.129119 |
| 2 | 23.32 | 5.1 | 9.6 | 20.183 | 6.898 | 5.707 | 4.318 | 8.142 | 1.129932 |
| 3 | 118.21 | 6.2 | 2 | 34.769 | 0.55 | 3.38 | 16.324 | 5.767 | 1.131633 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.022 | 1.2 | 1.834 / 37.3 | element 1 |
| 2 | 26.69 | 3.87 | 1.437 / 95.1 | element 2 |
| 3 | -815 | 0.1 | air |  |
| 4 | 26.245 | 2.87 | 1.59282 / 68.6 | element 3 |
| 5 | 141.051 | d5 | air |  |
| 6 | 277.755 | 0.7 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 6.109 | 2.29 | air | asphere |
| 8 | 23.476 | 1.11 | 1.834 / 37.3 | element 5 |
| 9 | 77.531 | 1.28 | air |  |
| 10 | -11.291 | 0.6 | 1.72916 / 54.7 | element 6 |
| 11 | 18.397 | 0.1 | air |  |
| 12 | 14.18 | 1.6 | 1.92286 / 20.9 | element 7 |
| 13 | 214.655 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 6.882 | 3 | 1.58913 / 61.2 | element 8, asphere |
| 16 | -16.69 | 0.1 | air | asphere |
| 17 | 18.144 | 1.77 | 1.618 / 63.4 | element 9 |
| 18 | -7.56 | 0.5 | 1.883 / 40.8 | element 10 |
| 19 | 5.941 | 0.54 | air |  |
| 20 | 8.192 | 2 | 1.48749 / 70.4 | element 11 |
| 21 | -8.192 | d21 | air |  |
| 22 | -16.371 | 0.75 | 1.4971 / 81.6 | element 12, asphere |
| 23 | 20.81 | d23 | air | asphere |
| 24 | 11.5 | 1.9 | 1.54358 / 55.7 | element 13, asphere |
| 25 | 38.151 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.964E-04 | -8.192E-07 | -7.889E-09 | 0 |
| 7 | 0 | 9.621E-05 | 4.721E-06 | 1.088E-07 | 5.578E-09 |
| 15 | -1 | -6.951E-05 | -9.894E-06 | -2.533E-07 | -7.626E-08 |
| 16 | 0 | -6.76E-05 | -1.161E-05 | -1.752E-06 | 0 |
| 22 | 0 | 3.497E-04 | 1.071E-04 | -8.486E-06 | 1.665E-07 |
| 23 | 0 | 3.25E-04 | 8.845E-05 | -5.074E-06 | 0 |
| 24 | 0 | -5.012E-04 | -2.57E-06 | -3.98E-07 | -7.153E-09 |
| 25 | 0 | -5.89E-04 | -9.475E-06 | -3.322E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.13 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.1 deg, position 1 | 3.66 | mm | 0.0732 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.32 | mm | 0.0933 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.13 | mm | 0.0117 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.6 deg, position 2 | 3.85 | mm | 0.077 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 118.21 | mm | 0.473 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.13 | mm | 0.0591 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.0 deg, position 3 | 3.85 | mm | 0.077 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 3.3589), `ih_3` (calculated 4.02346): the printed height
  may be that of the image sensor, or a rounded field angle.
