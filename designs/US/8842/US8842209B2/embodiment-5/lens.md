# Zoom lens, 13 elements, 13.502 to 81.001 mm, f/4.15 to 5.8

- lens: US8842209B2/embodiment-5
- source: US8842209B2
- example: Embodiment 5, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.502 to 81.001
- f_number: 4.15 to 5.8
- half_field_deg: 39.35 to 7.92
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 13 elements and 9 aspheric surfaces. The focal length is 13.502
to 81.001 mm at f/4.15 to 5.8, with a half field of 39.35 to 7.92 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d2 | d9 | d12 | d19 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 13.5018 | 4.15076 | 39.3542 | 2.7655 | 25.9558 | 19.6131 | 1.6 | 5.5374 | 14.461631 |
| 2 | 33.0689 | 5.13167 | 19.1808 | 16.9948 | 11.7282 | 8.6892 | 4.4082 | 13.6514 | 14.526957 |
| 3 | 81.0015 | 5.80068 | 7.9232 | 27.7019 | 1 | 0.7 | 12.9018 | 13.1681 | 14.615769 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.8762 | 9.6328 | 1.57773 / 62.7 | element 1 |
| 2 | -661.4561 | d2 | air | asphere |
| 3 | -156.9496 | 0.1 | 1.51358 / 51.6 | element 2, asphere |
| 4 | 794.2956 | 1 | 1.91082 / 35.2 | element 3 |
| 5 | 13.8679 | 6.1499 | air |  |
| 6 | -25.2362 | 0.6 | 1.883 / 40.8 | element 4 |
| 7 | 209.4078 | 0.2 | air |  |
| 8 | 65.4404 | 2.2827 | 1.95906 / 17.5 | element 5 |
| 9 | -55.4272 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 54.9737 | 1.0096 | 1.92647 / 27.3 | element 6 |
| 12 | 140.2144 | d12 | air |  |
| 13 | 11.5095 | 5.1646 | 1.51845 / 70 | element 7, asphere |
| 14 | -29.6638 | 0.2 | air | asphere |
| 15 | 53.5578 | 2.5706 | 1.5168 / 64.2 | element 8 |
| 16 | -35.5058 | 0.55 | 2.001 / 29.1 | element 9 |
| 17 | 14.4184 | 1.3 | air |  |
| 18 | 17.2119 | 5.7047 | 1.58913 / 61.3 | element 10, asphere |
| 19 | -20.9047 | d19 | air | asphere |
| 20 | -479.4141 | 4.6608 | 1.92286 / 20.9 | element 11 |
| 21 | -10.4785 | 0.8 | 1.88202 / 37.2 | element 12 |
| 22 | 14.8542 | d22 | air | asphere |
| 23 | 33.4997 | 4.0023 | 1.51845 / 70 | element 13, asphere |
| 24 | -168.1708 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.35387E-06 | -2.77397E-09 | 1.24762E-11 | -2.11268E-14 |
| 3 | 0 | 3.09025E-05 | -2.03946E-07 | 1.22351E-09 | -3.34324E-12 |
| 13 | 0 | -6.11018E-05 | -4.84088E-08 | -2.73108E-09 | -1.00566E-11 |
| 14 | 0 | 5.0844E-06 | 7.69362E-07 | -9.13172E-09 | 4.1851E-11 |
| 18 | 0 | -9.66849E-05 | -3.46095E-08 | 1.73619E-08 | -1.01549E-10 |
| 19 | 0 | 1.60513E-06 | -3.99441E-07 | 1.86779E-08 | -6.91678E-11 |
| 22 | 0 | 2.84621E-05 | 5.43768E-07 | -1.53477E-08 | 1.63961E-10 |
| 23 | 0 | 9.62399E-06 | -5.77267E-07 | 9.07172E-09 | -6.96748E-11 |
| 24 | 0 | -2.4388E-05 | -8.03498E-07 | 1.04752E-08 | -6.92387E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.5018 | mm | 0.054 | printed | TABLE-US-00014 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.6 | mm | 0.0584 | printed | TABLE-US-00014 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.3542 deg, position 1 | 10 | mm | 0.2 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 33.0689 | mm | 0.132 | printed | TABLE-US-00014 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.6 | mm | 0.0584 | printed | TABLE-US-00014 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.1808 deg, position 2 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 81.0015 | mm | 0.324 | printed | TABLE-US-00014 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.6 | mm | 0.0584 | printed | TABLE-US-00014 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.9232 deg, position 3 | 10.815 | mm | 0.216 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 14.4616): printed BF 14.6 is nominal; the table's paraxial
  focus is 14.46.
- **Doubtful value** `bf_2` (calculated 14.527): printed BF 14.6 is nominal; the table's paraxial
  focus is 14.53.
