# Zoom lens, 17 elements, 25.8 to 94.05 mm, f/3.55 to 3.54

- lens: US8922699B2/embodiment-3
- source: US8922699B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 94.05
- f_number: 3.55 to 3.54
- half_field_deg: 28.86 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 17
elements and 4 aspheric surfaces. The focal length is 25.8 to 94.05 mm at f/3.55 to 3.54, with a
half field of 28.86 to 7.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 25.8 | 3.55 | 28.86 | 1.2 | 20.722 | 0.992 | 7.039 |
| 2 | 49.26 | 3.55 | 14.72 | 11.42 | 10.502 | 2.966 | 5.065 |
| 3 | 94.05 | 3.54 | 7.7 | 19.422 | 2.5 | 1.295 | 6.736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.151 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 45.3791 | 7.062 | 1.59282 / 68.6 | element 2 |
| 3 | -206.2532 | 0.3 | air |  |
| 4 | 32.7607 | 5.44 | 1.72916 / 54.7 | element 3 |
| 5 | 113.5786 | d5 | air |  |
| 6 | 167.8802 | 1.1 | 2.001 / 29.1 | element 4 |
| 7 | 14.5482 | 3.49 | air |  |
| 8 | -36.5927 | 0.8 | 1.91082 / 35.3 | element 5 |
| 9 | 75.0805 | 0.5 | air |  |
| 10 | 32.2931 | 2.54 | 1.94595 / 18 | element 6 |
| 11 | -42.1327 | 0.565 | air |  |
| 12 | -23.9549 | 0.8 | 1.7725 / 49.6 | element 7 |
| 13 | -154.0309 | d13 | air |  |
| 14 | infinity | 1.2 | air | stop |
| 15 | 17.0341 | 3.065 | 1.59201 / 67 | element 8, asphere |
| 16 | 306.9653 | 2.5 | air | asphere |
| 17 | 49.9891 | 3.884 | 1.61881 / 63.9 | element 9, asphere |
| 18 | -22.3637 | 0.8 | 1.69895 / 30.1 | element 10 |
| 19 | -47.7575 | 0.5 | air |  |
| 20 | 26.2682 | 0.8 | 1.91082 / 35.3 | element 11 |
| 21 | 10.8384 | 5.107 | 1.5168 / 64.2 | element 12 |
| 22 | -27.0894 | d22 | air |  |
| 23 | 66.4235 | 1.708 | 1.84666 / 23.8 | element 13 |
| 24 | -104.4315 | 0.7 | 1.72916 / 54.7 | element 14 |
| 25 | 13.9764 | 0.25 | 1.5361 / 41.2 | element 15 |
| 26 | 14.2233 | d26 | air | asphere |
| 27 | -22.8967 | 3.876 | 1.48749 / 70.5 | element 16 |
| 28 | -9.7361 | 1.2 | 1.91082 / 35.3 | element 17 |
| 29 | -17.7267 | 16.461 | air |  |
| 30 | infinity | 2 | 1.5168 / 64.2 |  |
| 31 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.8468 | 4.13354E-05 | 1.44507E-07 | -1.21059E-10 | 4.59113E-12 |
| 16 | 0 | 4.76472E-05 | 1.71459E-07 | 0 | 0 |
| 17 | 0 | -1.51881E-05 | 4.62539E-08 | -5.1064E-10 | 1.31745E-12 |
| 26 | 0 | -1.73573E-06 | -1.92263E-07 | -6.02862E-10 | 9.86063E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 49.26 | mm | 0.197 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 94.05 | mm | 0.376 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
