# Zoom lens, 12 elements, 4.76 to 16 mm, f/3.39 to 5.25

- lens: US7911706B2/example-1
- source: US7911706B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 16
- f_number: 3.39 to 5.25
- half_field_deg: 40.07 to 12.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 16 mm at f/3.39 to 5.25, with a half field of 40.07 to 12.86 degrees. The table gives 3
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
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.39 | 40.07 | 1.2186 | 7.5858 | 6.7709 | 5.6475 | 0.602568 |
| 2 | 10.895 | 4.37 | 18.62 | 6.2361 | 2.5683 | 3.1651 | 9.2532 | 0.603001 |
| 3 | 16 | 5.25 | 12.86 | 7.7544 | 1.05 | 1.1 | 11.3183 | 0.603502 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6052 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 9.2332 | 1.95 | air |  |
| 3 | 20.5794 | 0.8 | 1.94594 / 17.98 | element 2 |
| 4 | 12.2688 | 1.95 | air |  |
| 5 | infinity | 10 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 17.1158 | 2.6 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -17.3727 | d8 | air |  |
| 9 | -32.1726 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 9.3884 | 1.03 | air | asphere |
| 11 | -28.0662 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 7.5136 | 1.37 | 1.94594 / 17.98 | element 6 |
| 13 | 71.7778 | d13 | air |  |
| 14 | 6.2231 | 1.47 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -30.2015 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 17.7088 | 1.85 | 1.6516 / 58.55 | element 8 |
| 18 | -3.7876 | 0.8 | 1.8348 / 42.71 | element 9 |
| 19 | 10.2556 | d19 | air |  |
| 20 | 11.4173 | 2.15 | 1.60602 / 57.44 | element 10 |
| 21 | -11.3941 | 0.2 | air | asphere |
| 22 | 5.7634 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 21.674 | 0.8 | 1.92286 / 20.88 | element 12 |
| 24 | 5.2619 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -5.3192 | 5.7533E-05 | -9.7251E-07 | 5.6654E-09 | -3.8484E-12 |
| 10 | -10 | 1.3708E-03 | -5.028E-05 | 1.6668E-06 | 7.8186E-09 |
| 14 | -0.578 | 1.7499E-04 | 1.7178E-05 | 9.9604E-07 | -1.153E-11 |
| 21 | -0.12 | 4.5013E-04 | -8.6183E-07 | 5.788E-07 | -2.6469E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.895 | mm | 0.0436 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
