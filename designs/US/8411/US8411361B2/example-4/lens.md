# Zoom lens, 13 elements, 5.17 to 17.25 mm, f/3.79 to 4.98

- lens: US8411361B2/example-4
- source: US8411361B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 17.25
- f_number: 3.79 to 4.98
- half_field_deg: 40.02 to 12.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, and optical apparatus and method for
forming an image of an object using the zoom lens". It has 13 elements and 5 aspheric surfaces. The
focal length is 5.17 to 17.25 mm at f/3.79 to 4.98, with a half field of 40.02 to 12.87 degrees. The
table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d22 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.79 | 40.02 | 0.8 | 7.5202 | 7.9043 | 4.117 | 0.591731 |
| 2 | 11.21 | 4.2 | 19.56 | 5.5718 | 2.7484 | 3.6209 | 8.4003 | 0.591297 |
| 3 | 17.2499 | 4.98 | 12.865 | 7.1202 | 1.2 | 1.0205 | 11.0004 | 0.587302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.5588 | 0.85 | 1.84666 / 23.78 | element 1 |
| 2 | 9.141 | 0.93 | air |  |
| 3 | 12.0609 | 1.87 | 1.48749 / 70.23 | element 2 |
| 4 | 22.6706 | 1 | air |  |
| 5 | infinity | 7.8 | 1.834 / 37.16 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 15.908 | 2.43 | 1.76802 / 49.24 | element 3, asphere |
| 8 | -19.2882 | d8 | air | asphere |
| 9 | 1405.3136 | 0.8 | 1.83441 / 37.28 | element 4 |
| 10 | 6.0514 | 1.2 | air | asphere |
| 11 | -9.3219 | 0.8 | 1.755 / 52.32 | element 5 |
| 12 | 9.8308 | 1.32 | 1.92286 / 18.9 | element 6 |
| 13 | -110.1293 | d13 | air |  |
| 14 | infinity | 0.2 | air | stop |
| 15 | 8.7802 | 1.45 | 1.7433 / 49.32 | element 7, asphere |
| 16 | -20.2367 | 0.2 | air |  |
| 17 | 6.9464 | 1.81 | 1.58313 / 59.37 | element 8 |
| 18 | -6.0891 | 0.8 | 1.883 / 40.76 | element 9 |
| 19 | 7.0138 | d19 | air |  |
| 20 | 12.845 | 3 | 1.59201 / 67.02 | element 10, asphere |
| 21 | -5.7031 | 0.8 | 1.84666 / 23.78 | element 11 |
| 22 | -9.3039 | d22 | air |  |
| 23 | 27.6756 | 2.21 | 1.48749 / 70.23 | element 12 |
| 24 | -6.4806 | 1.2 | 1.90366 / 31.31 | element 13 |
| 25 | -100.2856 | 0.6 | air |  |
| 26 | infinity | 0.6 | 1.54437 / 70.51 |  |
| 27 | infinity | 1.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.926 | -1.2657E-04 | 1.0474E-06 | -4.4623E-08 | 1.0028E-09 |
| 8 | -8.8335 | -1.72E-04 | 2.7826E-06 | -6.0027E-08 | 1.0538E-09 |
| 10 | -9.4402 | 4.9173E-03 | -3.8781E-04 | 2.498E-05 | -6.0664E-07 |
| 15 | -9.3597 | 1.7672E-03 | -6.498E-05 | 4E-06 | -1.5423E-07 |
| 20 | -3.322 | -1.0102E-04 | 9.0886E-06 | -6.0404E-07 | 1.6984E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.02 deg, position 1 | 4.05 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.21 | mm | 0.0448 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5999 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.56 deg, position 2 | 4.05 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.2499 | mm | 0.069 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6003 | mm | 0.00862 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.865 deg, position 3 | 4.05 | mm | 0.081 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `bf_1` (calculated 0.591731), `bf_2` (calculated 0.591297), `bf_3` (calculated
  0.587302): table 4 repeats Example 1's Bf row (0.5999, 0.5999, 0.6003); the table itself focuses
  at 0.592-0.587.
