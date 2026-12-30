# Zoom lens, 15 elements, 14 to 100 mm, f/3.6 to 5.7

- lens: US10007099B2/table-7
- source: US10007099B2
- example: TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14 to 100
- f_number: 3.6 to 5.7
- half_field_deg: 37.686 to 6.173
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta, Inc. from the patent "Variable-magnification optical system, imaging
optical device, and digital appliance". It has 15 elements and 6 aspheric surfaces. The focal length
is 14 to 100 mm at f/3.6 to 5.7, with a half field of 37.686 to 6.173 degrees. The table gives 3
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d22 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14 | 3.6 | 37.686 | 1.416 | 20.604 | 8.209 | 3.68 | 0.916 | 1.076 |
| 2 | 37.42 | 5.003 | 16.12 | 12.773 | 9.508 | 8.158 | 3.732 | 14.482 | 1.056 |
| 3 | 100 | 5.7 | 6.173 | 24.705 | 1.97 | 9.517 | 2.373 | 19.948 | 0.991 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.692 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 33.275 | 6.163 | 1.49700 / 81.61 | element 2 |
| 3 | 338.133 | 0.3 | air |  |
| 4 | 33.430 | 4.469 | 1.69680 / 55.48 | element 3 |
| 5 | 121.392 | d5 | air |  |
| 6 | 900.526 | 1.2 | 1.91082 / 35.25 | element 4 |
| 7 | 9.533 | 4.966 | air |  |
| 8 | 376.111 | 0.8 | 1.77250 / 49.65 | element 5 |
| 9 | 28.891 | 0.602 | air |  |
| 10 | 28.693 | 2.799 | 1.84666 / 23.78 | element 6, asphere |
| 11 | -64.608 | 1 | air | asphere |
| 12 | -39.469 | 0.8 | 1.83481 / 42.72 | element 7 |
| 13 | 26.388 | 1.835 | 1.84666 / 23.78 | element 8 |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.93 | air | stop |
| 16 | 10.722 | 3.391 | 1.73077 / 40.50 | element 9, asphere |
| 17 | -91.497 | 2.011 | air | asphere |
| 18 | -107.198 | 1.143 | 1.90366 / 31.31 | element 10 |
| 19 | 7.485 | 4.661 | 1.49700 / 81.61 | element 11 |
| 20 | -31.084 | d20 | air |  |
| 21 | 33.824 | 2.923 | 1.58313 / 59.38 | element 12, asphere |
| 22 | -45.302 | d22 | air | asphere |
| 23 | -68.702 | 1 | 1.80420 / 46.49 | element 13 |
| 24 | 61.291 | 1.094 | 1.78472 / 25.72 | element 14 |
| 25 | 75.683 | d25 | air |  |
| 26 | 7769.088 | 1.159 | 1.83481 / 42.72 | element 15 |
| 27 | -331.545 | 11.25 | air |  |
| 28 | infinity | 4.2 | 1.51680 / 64.20 | prism, filter or cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | 9.1577E-07 | -2.01406E-07 | -4.84394E-09 |
| 11 | 0 | -5.00636E-05 | -3.22182E-07 | -6.52489E-09 |
| 16 | 0 | -3.91008E-05 | -2.99751E-08 | 2.32568E-09 |
| 17 | 0 | 2.48704E-05 | 2.47912E-07 | 1.66315E-09 |
| 21 | 0 | -7.22289E-05 | -1.94517E-06 | 0 |
| 22 | 0 | -6.45725E-05 | -1.84095E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.076 | mm | 0.007 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.686 deg, position 1 | 9.699 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 37.42 | mm | 0.15 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.056 | mm | 0.0187 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.12 deg, position 2 | 10.857 | mm | 0.217 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 100 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.991 | mm | 0.05 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.173 deg, position 3 | 10.98 | mm | 0.22 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
