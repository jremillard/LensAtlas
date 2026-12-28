# Zoom lens, 6 elements, 17.033 to 32.645 mm, f/5.24 to 7.26

- lens: US8576493B2/embodiment-2
- source: US8576493B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.033 to 32.645
- f_number: 5.24 to 7.26
- half_field_deg: 35.84 to 18.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 6 elements and 4 aspheric surfaces. The focal length is 17.033
to 32.645 mm at f/5.24 to 7.26, with a half field of 35.84 to 18.7 degrees. The table gives 3
positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d13 |
|---|---|---|---|---|---|---|
| 1 | 17.033 | 5.23582 | 35.8414 | 5.3449 | 18.071 | 28.112467 |
| 2 | 23.4947 | 6.02823 | 25.9297 | 6.0298 | 9.4848 | 34.361808 |
| 3 | 32.6451 | 7.26223 | 18.7032 | 5.6617 | 3.1421 | 43.209784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145 | 1.2 | 1.72342 / 38 | element 1 |
| 2 | 15.6312 | 8.5899 | air |  |
| 3 | 49.7727 | 3.6009 | 1.6074 / 27 | element 2 |
| 4 | -34.7329 | d4 | air | asphere |
| 5 | -24.8576 | 1 | 1.5436 / 56 | element 3 |
| 6 | 65.5445 | d6 | air | asphere |
| 7 | infinity | 1.2 | air | stop |
| 8 | 9.5724 | 2.4259 | 1.58913 / 61.3 | element 4, asphere |
| 9 | -36.9841 | 2.5738 | air | asphere |
| 10 | -80.2626 | 1 | 1.69895 / 30 | element 5 |
| 11 | 10.8474 | 4.2438 | air |  |
| 12 | 42.4175 | 1.9813 | 1.58913 / 61.3 | element 6 |
| 13 | -31.1207 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 4.88473E-07 | -1.09035E-07 | 2.7708E-10 | 2.39827E-13 |
| 6 | 0 | -3.736E-05 | 1.02232E-06 | -1.79321E-08 | 1.26774E-10 |
| 8 | 0 | 9.13067E-05 | 8.1933E-06 | -1.76444E-08 | 2.56729E-08 |
| 9 | 0 | 3.11191E-04 | 8.11953E-06 | 1.53909E-07 | 3.19097E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.033 | mm | 0.0681 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 28.11247 | mm | 0.112 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.8414 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 23.4947 | mm | 0.094 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 34.36179 | mm | 0.137 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.9297 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 32.6451 | mm | 0.131 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.20972 | mm | 0.173 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 18.7032 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
