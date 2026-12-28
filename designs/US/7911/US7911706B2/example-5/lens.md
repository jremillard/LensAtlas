# Zoom lens, 12 elements, 4.76 to 19.2 mm, f/3.47 to 5.75

- lens: US7911706B2/example-5
- source: US7911706B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 19.2
- f_number: 3.47 to 5.75
- half_field_deg: 40.1 to 10.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 19.2 mm at f/3.47 to 5.75, with a half field of 40.1 to 10.77 degrees. The table gives 3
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
| 1 | 4.76 | 3.47 | 40.1 | 1.2308 | 9.34 | 8.5106 | 5.2744 | 0.601459 |
| 2 | 10.8344 | 4.34 | 18.65 | 7.1168 | 3.4541 | 4.5925 | 9.1924 | 0.604517 |
| 3 | 19.2 | 5.75 | 10.77 | 9.5209 | 1.05 | 1.1 | 12.6849 | 0.613972 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.2732 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 8.3539 | 2.29 | air |  |
| 3 | 22.2424 | 0.8 | 2.00069 / 25.46 | element 2 |
| 4 | 14.8265 | 1.6 | air |  |
| 5 | infinity | 8.8 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 19.9314 | 2.56 | 1.76802 / 49.24 | element 3, asphere |
| 8 | -16.2242 | d8 | air |  |
| 9 | -21.2094 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 9.8366 | 1 | air | asphere |
| 11 | -34.3738 | 0.8 | 1.83481 / 42.71 | element 5 |
| 12 | 7.9969 | 1.47 | 1.94594 / 17.98 | element 6 |
| 13 | -1158.0055 | d13 | air |  |
| 14 | 6.6673 | 1.51 | 1.59201 / 67.05 | element 7, asphere |
| 15 | -28.2642 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 11.6221 | 1.85 | 1.64 / 60.08 | element 8 |
| 18 | -4.6955 | 0.8 | 1.883 / 40.76 | element 9 |
| 19 | 8.8567 | d19 | air |  |
| 20 | 9.5123 | 2.5 | 1.59201 / 67.05 | element 10 |
| 21 | -12.9644 | 0.2 | air | asphere |
| 22 | 7.1445 | 2.15 | 1.497 / 81.54 | element 11 |
| 23 | -85.613 | 0.8 | 1.79504 / 28.54 | element 12 |
| 24 | 5.8608 | d24 | air |  |
| 25 | infinity | 0.6 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -8.6332 | 8.1356E-05 | -1.1855E-06 | 1.091E-08 | -6.9554E-11 |
| 10 | -10 | 1.1174E-03 | -4.2945E-05 | 1.3369E-06 | -3.3511E-09 |
| 14 | -0.5064 | 1.6354E-04 | 5.3401E-06 | 9.863E-07 | -2.7231E-08 |
| 21 | 1.0477 | 5.2136E-04 | 6.2688E-07 | 2.6776E-07 | -1.2539E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 10.8344 | mm | 0.0433 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.2 | mm | 0.0768 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
