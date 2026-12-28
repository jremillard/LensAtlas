# Zoom lens, 16 elements, 28.7 to 102.38 mm, f/3.6 to 5.7

- lens: US9726865B2/embodiment-1
- source: US9726865B2
- example: Numerical Embodiment 1, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 102.38
- f_number: 3.6 to 5.7
- half_field_deg: 38.1 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 16 elements
and 3 aspheric surfaces. The focal length is 28.7 to 102.38 mm at f/3.6 to 5.7, with a half field of
38.1 to 11.7 degrees. The table gives 3 positions.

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
| 1 | 28.7 | 3.6 | 38.1 | 3.978 | 17.516 | 2.15 | 9.416 | 43.834965 |
| 2 | 54.99 | 4.6 | 21.1 | 21.488 | 7.822 | 6.879 | 4.688 | 57.554152 |
| 3 | 102.38 | 5.7 | 11.7 | 38.964 | 1.9 | 9.716 | 1.85 | 74.988048 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1208.96 | 1.96 | 1.84666 / 23.8 | element 1 |
| 2 | 110.306 | 5.07 | 1.816 / 46.6 | element 2 |
| 3 | -518.616 | 0.1 | air |  |
| 4 | 49.637 | 3.91 | 1.816 / 46.6 | element 3 |
| 5 | 79.494 | d5 | air |  |
| 6 | 81.778 | 0.15 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 64.271 | 1.1 | 1.883 / 40.8 | element 5 |
| 8 | 14.655 | 5.69 | air |  |
| 9 | -43.844 | 0.82 | 1.72916 / 54.7 | element 6 |
| 10 | 47.989 | 0.48 | air |  |
| 11 | 29.516 | 4.71 | 1.72825 / 28.5 | element 7 |
| 12 | -29.402 | 0.71 | air |  |
| 13 | -21.069 | 0.8 | 1.788 / 47.4 | element 8 |
| 14 | -58.831 | d14 | air |  |
| 15 | infinity | 0.91 | air | stop |
| 16 | 31.214 | 2.75 | 1.6968 / 55.5 | element 9 |
| 17 | -171.68 | 0.1 | air |  |
| 18 | 28.446 | 1.04 | 1.8 / 29.9 | element 10 |
| 19 | 13.443 | 5.4 | 1.497 / 81.6 | element 11 |
| 20 | -100.868 | d20 | air |  |
| 21 | -39.83 | 0.8 | 1.60311 / 60.7 | element 12 |
| 22 | 24.992 | 1.72 | 1.84666 / 23.8 | element 13 |
| 23 | 62.616 | d23 | air |  |
| 24 | 63.837 | 6 | 1.58913 / 61.2 | element 14, asphere |
| 25 | -25.726 | 0.77 | air | asphere |
| 26 | -174.966 | 1 | 1.72047 / 34.7 | element 15 |
| 27 | 18.437 | 5.76 | 1.618 / 63.4 | element 16 |
| 28 | 142.496 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.315E-05 | 7.792E-09 | -1.085E-10 | 6.816E-13 |
| 24 | 0 | -1.28E-05 | -1.703E-08 | 6.628E-10 | 4.269E-13 |
| 25 | 0 | 9.22E-06 | 2.232E-08 | -1.534E-10 | 3.866E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 43.84 | mm | 0.175 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.1 deg, position 1 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 54.99 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.56 | mm | 0.23 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.1 deg, position 2 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 102.38 | mm | 0.41 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75 | mm | 0.3 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.7 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
