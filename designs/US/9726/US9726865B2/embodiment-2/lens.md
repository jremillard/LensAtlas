# Zoom lens, 16 elements, 28.82 to 102.34 mm, f/3.6 to 5.7

- lens: US9726865B2/embodiment-2
- source: US9726865B2
- example: Numerical Embodiment 2, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.82 to 102.34
- f_number: 3.6 to 5.7
- half_field_deg: 38 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.82 to 102.34 mm at f/3.6 to 5.7, with a half field
of 38 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d23 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.82 | 3.6 | 38 | 3.157 | 19.652 | 1.5 | 11.402 | 43.229786 |
| 2 | 54.96 | 4.6 | 21.1 | 17.72 | 7.807 | 7.612 | 5.289 | 58.618923 |
| 3 | 102.34 | 5.7 | 11.6 | 37.355 | 1.7 | 11.179 | 1.723 | 78.100198 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 317.915 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 114.678 | 4.82 | 1.72916 / 54.7 | element 2 |
| 3 | -779.948 | 0.1 | air |  |
| 4 | 44.79 | 4.44 | 1.788 / 47.4 | element 3 |
| 5 | 60.024 | d5 | air |  |
| 6 | 61.391 | 0.4 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 61.391 | 1.1 | 1.883 / 40.8 | element 5 |
| 8 | 15.081 | 6.13 | air |  |
| 9 | -51.515 | 0.82 | 1.72916 / 54.7 | element 6 |
| 10 | 48.231 | 0.49 | air |  |
| 11 | 29.5 | 4.41 | 1.76182 / 26.5 | element 7 |
| 12 | -32.699 | 0.61 | air |  |
| 13 | -23.744 | 0.8 | 1.883 / 40.8 | element 8 |
| 14 | -102.204 | d14 | air |  |
| 15 | infinity | 3.66 | air | stop |
| 16 | 53.039 | 3.31 | 1.618 / 63.4 | element 9 |
| 17 | -52.837 | 0.1 | air |  |
| 18 | 25.42 | 1 | 1.80518 / 25.4 | element 10 |
| 19 | 14.919 | 5.78 | 1.497 / 81.6 | element 11 |
| 20 | -115.174 | d20 | air |  |
| 21 | -52.243 | 2.25 | 1.762 / 40.1 | element 12 |
| 22 | 19.185 | 2.92 | 1.84666 / 23.8 | element 13 |
| 23 | 124.09 | d23 | air |  |
| 24 | 154.222 | 5.85 | 1.618 / 63.4 | element 14, asphere |
| 25 | -27.944 | 0.1 | air | asphere |
| 26 | -100.959 | 1 | 1.60342 / 38 | element 15 |
| 27 | 16.991 | 7.5 | 1.51633 / 64.1 | element 16 |
| 28 | 194.847 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.748E-06 | 3.368E-09 | -2.702E-11 | 2.669E-13 |
| 24 | 0 | -6.024E-06 | -2.658E-08 | 6.928E-10 | -3.893E-13 |
| 25 | 0 | 9.253E-06 | -1.513E-09 | 2.079E-10 | 1.394E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.82 | mm | 0.115 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.23 | mm | 0.173 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.0 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 54.96 | mm | 0.22 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.61 | mm | 0.234 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 102.34 | mm | 0.409 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.09 | mm | 0.312 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.6 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
