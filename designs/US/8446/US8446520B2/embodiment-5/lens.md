# Zoom lens, 8 elements, 5.275 to 12.37 mm, f/2.07 to 2.9

- lens: US8446520B2/embodiment-5
- source: US8446520B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.275 to 12.37
- f_number: 2.07 to 2.9
- half_field_deg: 45.46 to 21.16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.275 to 12.37 mm at f/2.07 to 2.9,
with a half field of 45.46 to 21.16 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2746 | 2.072 | 45.4615 | 20.6391 | 4.4541 | 4.6411 | 3.659 | 0.893823 |
| 2 | 8.0479 | 2.42052 | 31.4763 | 9.1232 | 4.1301 | 6.4485 | 4.8944 | 0.886768 |
| 3 | 12.3696 | 2.90092 | 21.1596 | 1.5 | 3 | 8.688 | 7.415 | 0.872715 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180 | 1.85 | 1.68966 / 53 | element 1 |
| 2 | 7.057 | 4.404 | air | asphere |
| 3 | 13.752 | 2.2 | 1.92286 / 20.9 | element 2 |
| 4 | 19.696 | d4 | air |  |
| 5 | 10.853 | 2.003 | 1.8047 / 41 | element 3, asphere |
| 6 | 125 | 0.5 | 1.7552 / 27.5 | element 4 |
| 7 | 13.135 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 10.63 | 2.524 | 1.68863 / 52.8 | element 5, asphere |
| 10 | -51.086 | 0.628 | air |  |
| 11 | 12.32 | 1.447 | 1.83481 / 42.7 | element 6 |
| 12 | -22.327 | 0.4 | 1.72825 / 28.3 | element 7 |
| 13 | 6.306 | d13 | air |  |
| 14 | 12.843 | 2.4 | 1.60602 / 57.4 | element 8 |
| 15 | 142.132 | d15 | air | asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -0.833929 | 6.02474E-05 | 5.1432E-07 | -3.69741E-09 | 2.97017E-11 | 0 |
| 5 | 2.55396 | -2.77018E-04 | -8.654E-06 | 1.94516E-07 | -1.20753E-08 | 0 |
| 9 | 0.102267 | -2.26353E-04 | 5.3552E-06 | -5.40727E-07 | 1.65403E-08 | 0 |
| 15 | 0 | 5.39823E-05 | 8.65875E-06 | -1.14875E-06 | 6.05261E-08 | -1.19039E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2746 | mm | 0.0211 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.89382 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.4615 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 8.0479 | mm | 0.0322 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88677 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 31.4763 deg, position 2 | 4.625 | mm | 0.0925 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 12.3696 | mm | 0.0495 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87271 | mm | 0.00618 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 21.1596 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
