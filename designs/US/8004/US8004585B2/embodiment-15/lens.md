# Zoom lens, 18 elements, 12.36 to 58.013 mm, f/3.53 to 5.79

- lens: US8004585B2/embodiment-15
- source: US8004585B2
- example: Embodiment 15, TABLE-US-00058 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 58.013
- f_number: 3.53 to 5.79
- half_field_deg: 44.63 to 10.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 18 elements and 5 aspheric surfaces. The focal length is 12.36
to 58.013 mm at f/3.53 to 5.79, with a half field of 44.63 to 10.52 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 17 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d21 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.3602 | 3.52521 | 44.633 | 0.3994 | 14.0462 | 2.5685 | 5.3954 | 14.96932 |
| 2 | 26.7801 | 4.71488 | 22.2493 | 11.8062 | 5.7627 | 3.0755 | 1.9456 | 27.096575 |
| 3 | 58.013 | 5.78858 | 10.5212 | 25.4291 | 1.4326 | 3.6755 | 1.1682 | 39.635338 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 43.6966 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 43.6966 | 3.8815 | 1.62299 / 58.1 | element 3 |
| 4 | 157.898 | 0.1 | air |  |
| 5 | 35.1584 | 4.4354 | 1.58913 / 61.3 | element 4 |
| 6 | 154.5891 | d6 | air |  |
| 7 | 44.7472 | 0.7 | 1.883 / 40.8 | element 5 |
| 8 | 8.7505 | 5.0583 | air |  |
| 9 | -26.4662 | 0.6 | 1.72916 / 54.7 | element 6 |
| 10 | 14.4141 | 0.01 | 1.56732 / 42.8 | element 7 |
| 11 | 14.4141 | 1.5551 | 1.94595 / 18 | element 8 |
| 12 | 25.7121 | 0.1 | air |  |
| 13 | 14.4846 | 1.9257 | 1.684 / 31.3 | element 9, asphere |
| 14 | 51.5314 | d14 | air |  |
| 15 | 51.4331 | 1.6302 | 1.68863 / 52.8 | element 10, asphere |
| 16 | -25.1177 | d16 | air | asphere |
| 17 | infinity | 1.5 | air | stop |
| 18 | 9.8331 | 4.4423 | 1.60311 / 60.7 | element 11 |
| 19 | -33.3017 | 0.01 | 1.56732 / 42.8 | element 12 |
| 20 | -33.3017 | 0.6 | 1.8061 / 33.3 | element 13 |
| 21 | 10.3775 | d21 | air |  |
| 22 | 26.6824 | 3.1068 | 1.6082 / 57.8 | element 14, asphere |
| 23 | -15.6906 | 0.8068 | air | asphere |
| 24 | -67.3638 | 2.7671 | 1.48749 / 70.4 | element 15 |
| 25 | -11.1552 | 0.01 | 1.56732 / 42.8 | element 16 |
| 26 | -11.1552 | 0.7 | 1.8061 / 33.3 | element 17 |
| 27 | 34.7082 | 2.3268 | air |  |
| 28 | 53.6174 | 2.3644 | 1.84666 / 23.8 | element 18 |
| 29 | -45.7026 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 13 | -1.08699 | 1.98621E-06 | 6.17544E-07 | -4.81601E-08 | 1.15961E-09 | -1.05549E-11 |
| 15 | 0 | -1.4159E-05 | 8.39493E-06 | -2.60947E-07 | 8.46868E-09 | 0 |
| 16 | 0 | 1.73948E-05 | 7.29318E-06 | -2.08987E-07 | 7.67727E-09 | 0 |
| 22 | -1.89956 | -2.26837E-05 | 4.15838E-07 | -2.91604E-08 | 2.58289E-10 | 7.19058E-12 |
| 23 | 0.6666 | 1.65507E-05 | 2.4638E-06 | -8.7879E-08 | 1.26195E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.3602 | mm | 0.0494 | printed | TABLE-US-00058 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.96922 | mm | 0.0599 | printed | TABLE-US-00058 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.633 deg, position 1 | 11 | mm | 0.22 | printed | TABLE-US-00058 or the text next to it |
| f_2 | focal length | position 2 | 26.7801 | mm | 0.107 | printed | TABLE-US-00058 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.09637 | mm | 0.108 | printed | TABLE-US-00058 or the text next to it |
| f_3 | focal length | position 3 | 58.013 | mm | 0.232 | printed | TABLE-US-00058 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 39.63498 | mm | 0.159 | printed | TABLE-US-00058 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
