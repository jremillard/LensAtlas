# Zoom lens, 14 elements, 41.56 to 182.131 mm, f/3.71 to 5.8

- lens: US7796344B2/example-2
- source: US7796344B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 41.56 to 182.131
- f_number: 3.71 to 5.8
- half_field_deg: 15.59 to 3.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 2 aspheric surfaces. The focal length is 41.56
to 182.131 mm at f/3.71 to 5.8, with a half field of 15.59 to 3.42 degrees. The table gives 3
positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d24 | d26 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 41.5596 | 3.70547 | 15.5868 | 1.42 | 14.2808 | 9.116 | 20.8421 | 1.5346 | 19.9269 | 1.019312 |
| 2 | 88.1623 | 4.32493 | 7.0732 | 27.8703 | 5.0996 | 7.3403 | 12.4878 | 1.0433 | 33.2659 | 1.019354 |
| 3 | 182.1306 | 5.80463 | 3.4237 | 40.9047 | 1.7207 | 1.4733 | 1.9989 | 1.8495 | 61.0598 | 1.018064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.0882 | 1.2003 | 1.84666 / 23.8 | element 1 |
| 2 | 61.1315 | 4.9658 | 1.497 / 81.6 | element 2 |
| 3 | -233.5587 | 0.2 | air |  |
| 4 | 47.7502 | 3.8353 | 1.48749 / 70.4 | element 3 |
| 5 | 206.9598 | d5 | air |  |
| 6 | -107.6072 | 0.8961 | 1.883 / 40.8 | element 4 |
| 7 | 21.034 | 0.2584 | air |  |
| 8 | 24.9222 | 2.4962 | 1.7847 / 26.1 | element 5 |
| 9 | -228.5365 | d9 | air |  |
| 10 | -37.4236 | 0.9027 | 1.83481 / 42.7 | element 6 |
| 11 | 27.1151 | 0.1 | air |  |
| 12 | 24.1645 | 1.6305 | 1.92286 / 20.9 | element 7 |
| 13 | 55.1097 | 7.1761 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | -198.7689 | 2.1966 | 1.497 / 81.6 | element 8 |
| 16 | -33.2081 | 0.1837 | air |  |
| 17 | 60.3333 | 2.2951 | 1.497 / 81.6 | element 9 |
| 18 | -114.4109 | 0.1578 | air |  |
| 19 | 170.0336 | 0.8989 | 1.84666 / 23.8 | element 10 |
| 20 | 28.3626 | 0.2032 | air |  |
| 21 | 29.805 | 3.6637 | 1.497 / 81.6 | element 11 |
| 22 | -61.7144 | 0.1989 | air |  |
| 23 | 32.3851 | 2.8852 | 1.58921 / 41 | element 12 |
| 24 | -215.7867 | d24 | air |  |
| 25 | -696.9053 | 0.958 | 1.691 / 54.7 | element 13, asphere |
| 26 | 18.4842 | d26 | air | asphere |
| 27 | 25.4209 | 1.6364 | 1.84666 / 23.8 | element 14 |
| 28 | 41.7067 | d28 | air |  |
| 29 | infinity | 4.2 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | -1.34852E-05 | 4.68839E-07 | -4.7169E-09 | 1.38874E-11 |
| 26 | 0 | -2.58833E-05 | 5.06789E-07 | -4.85574E-09 | 7.62677E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 41.5596 | mm | 0.166 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.02055 | mm | 0.0208 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.5868 deg, position 1 | 11.03 | mm | 0.221 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 88.1623 | mm | 0.353 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.02107 | mm | 0.0441 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 7.0732 deg, position 2 | 11.03 | mm | 0.221 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 182.1306 | mm | 0.729 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.02173 | mm | 0.0911 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.4237 deg, position 3 | 11.03 | mm | 0.221 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
