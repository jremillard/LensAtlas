# Zoom lens, 12 elements, 4.76 to 16.83 mm, f/3.61 to 5.31

- lens: US7911706B2/example-3
- source: US7911706B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 16.83
- f_number: 3.61 to 5.31
- half_field_deg: 40.04 to 12.25
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 16.83 mm at f/3.61 to 5.31, with a half field of 40.04 to 12.25 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.61 | 40.04 | 1.2203 | 8.1217 | 6.7033 | 5.8354 | 0.605403 |
| 2 | 10.895 | 4.48 | 18.65 | 6.3686 | 2.9734 | 3.1869 | 9.3517 | 0.607223 |
| 3 | 16.83 | 5.31 | 12.25 | 8.2935 | 1.0485 | 1.1 | 11.4386 | 0.609162 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6003 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 9.1299 | 1.95 | air |  |
| 3 | 20.0061 | 0.8 | 1.94594 / 17.98 | element 2 |
| 4 | 12.2378 | 1.95 | air |  |
| 5 | infinity | 10 | 1.834 / 37.16 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 17.6318 | 2.59 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -17.0143 | d8 | air |  |
| 9 | -95.1601 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 9.6243 | 1.05 | air | asphere |
| 11 | -18.7968 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 7.0462 | 1.31 | 1.94594 / 17.98 | element 6 |
| 13 | 49.4372 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 5.7357 | 1.66 | 1.58913 / 61.25 | element 7, asphere |
| 16 | -13.841 | 0.2 | air |  |
| 17 | 27.9825 | 1.85 | 1.6516 / 58.55 | element 8 |
| 18 | -4.2034 | 0.8 | 1.83481 / 42.71 | element 9 |
| 19 | 7.6543 | d19 | air |  |
| 20 | 11.0138 | 2.15 | 1.60602 / 57.44 | element 10 |
| 21 | -11.6568 | 0.2 | air | asphere |
| 22 | 6.7719 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 43.7568 | 0.8 | 1.92286 / 20.88 | element 12 |
| 24 | 6.2063 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -4.5829 | 3.1195E-05 | -6.5188E-07 | 8.6095E-10 | 4.2745E-11 |
| 10 | -10 | 1.3893E-03 | -3.2887E-05 | -2.9925E-07 | 1.1579E-07 |
| 15 | -0.8033 | 5.0256E-05 | 6.1634E-06 | 2.2998E-06 | -1.2189E-07 |
| 21 | -0.3102 | 3.7981E-04 | 7.2724E-06 | -9.6564E-08 | -5.0538E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 10.895 | mm | 0.0436 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 16.83 | mm | 0.0673 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
