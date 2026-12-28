# Zoom lens, 14 elements, 3.7 to 241.595 mm, f/3.4 to 6.73

- lens: US9904042B2/embodiment-4
- source: US9904042B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.7 to 241.595
- f_number: 3.4 to 6.73
- half_field_deg: 47.87 to 0.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, imaging device and camera". It has 14 elements and 6 aspheric surfaces. The focal length is
3.7 to 241.595 mm at f/3.4 to 6.73, with a half field of 47.87 to 0.91 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d7 | d14 | d22 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.7003 | 3.40044 | 47.874 | 0.7 | 38 | 1.8 | 4 | 7.4855 | 1.182872 |
| 2 | 29.9025 | 6.1847 | 7.2988 | 43.4264 | 9.6915 | 20.9317 | 5 | 2.54 | 1.183956 |
| 3 | 241.5946 | 6.72954 | 0.913 | 68.2003 | 1.5 | 15.1409 | 36.3686 | 1 | 1.104136 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 183.9847 | 1.7 | 1.8061 / 33.3 | element 1 |
| 2 | 67.9243 | 4.3818 | 1.497 / 81.6 | element 2 |
| 3 | -1488.0918 | 0.2 | air |  |
| 4 | 63.9644 | 3.1062 | 1.497 / 81.6 | element 3 |
| 5 | 338.345 | 0.2 | air |  |
| 6 | 62.143 | 2.0657 | 1.59282 / 68.6 | element 4 |
| 7 | 118.1606 | d7 | air |  |
| 8 | 110.1707 | 1 | 1.8042 / 46.5 | element 5, asphere |
| 9 | 8.5524 | 6.525 | air | asphere |
| 10 | -15.9777 | 0.5 | 1.834 / 37.3 | element 6 |
| 11 | 24.1224 | 1.9483 | 1.94595 / 18 | element 7 |
| 12 | -130.5254 | 0.2 | air |  |
| 13 | 36.3269 | 1.2672 | 1.94595 / 18 | element 8 |
| 14 | 130.1599 | d14 | air |  |
| 15 | infinity | 0.866 | air | stop |
| 16 | 10.8189 | 2.9826 | 1.60602 / 57.4 | element 9, asphere |
| 17 | -64.5679 | 1.4038 | air | asphere |
| 18 | 25.9834 | 2.0488 | 1.497 / 81.6 | element 10 |
| 19 | -41.8015 | 0.5 | 1.8061 / 33.3 | element 11 |
| 20 | 10.091 | 0.7596 | air |  |
| 21 | 16.2286 | 2.6496 | 1.497 / 81.6 | element 12 |
| 22 | -15.9704 | d22 | air |  |
| 23 | -96.5523 | 1 | 1.497 / 81.6 | element 13 |
| 24 | 18.4248 | d24 | air |  |
| 25 | 15.5915 | 2.3633 | 1.5441 / 56.1 | element 14, asphere |
| 26 | -28.6517 | d26 | air | asphere |
| 27 | infinity | 1 | 1.5168 / 64.2 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 3.71891E-05 | -1.5262E-07 | -6.22383E-10 | 3.42906E-12 |
| 9 | 0 | 1.28467E-05 | -6.55779E-07 | 3.18057E-08 | -5.54881E-10 |
| 16 | -1.46742 | 1.06548E-04 | -3.95334E-07 | 2.32214E-08 | -3.07692E-10 |
| 17 | 0 | 9.6172E-05 | -7.66559E-07 | 2.05604E-08 | -3.21656E-10 |
| 25 | 0 | -9.31931E-05 | 5.33764E-06 | -9.1896E-08 | 2.42305E-09 |
| 26 | 0 | -2.1355E-05 | 2.42195E-06 | 1.65201E-07 | -3.08081E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.7003 | mm | 0.0148 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.18296 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.874 deg, position 1 | 3.408 | mm | 0.0682 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 29.9025 | mm | 0.12 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.18464 | mm | 0.015 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 241.5946 | mm | 0.966 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.11143 | mm | 0.121 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
