# Zoom lens, 11 elements, 5.551 to 37.065 mm, f/3.41 to 6.43

- lens: US8665532B2/embodiment-7
- source: US8665532B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.551 to 37.065
- f_number: 3.41 to 6.43
- half_field_deg: 37.3 to 5.96
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 11 elements and 5 aspheric surfaces. The focal length is 5.551 to 37.065 mm at f/3.41 to
6.43, with a half field of 37.3 to 5.96 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.5506 | 3.40654 | 37.3049 | 0.33 | 10.4477 | 4.9562 | 4.0491 | 0.495281 |
| 2 | 14.3299 | 4.86979 | 15.1093 | 5.978 | 4.9511 | 11.9061 | 3.1279 | 0.462579 |
| 3 | 37.065 | 6.43021 | 5.9559 | 11.6037 | 0.89 | 18.5023 | 2.5884 | 0.456183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4606 | 0.65 | 1.84666 / 23.8 | element 1 |
| 2 | 11.391 | 0.01 | 1.56732 / 42.8 | element 2 |
| 3 | 11.391 | 3.2741 | 1.58332 / 59.1 | element 3 |
| 4 | -184.1644 | d4 | air | asphere |
| 5 | 140.1415 | 0.3 | 1.52996 / 55.8 | element 4 |
| 6 | 4.678 | 2.7841 | air | asphere |
| 7 | -11.1555 | 0.3 | 1.816 / 46.6 | element 5 |
| 8 | 16.4997 | 0.5074 | air |  |
| 9 | 12.7439 | 0.9157 | 1.92286 / 20.9 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | infinity | 0.3 | air | stop |
| 12 | 4.2962 | 2.4803 | 1.497 / 81.6 | element 7 |
| 13 | -19.0739 | 0.1 | air |  |
| 14 | 7.5703 | 1.1822 | 1.52996 / 55.8 | element 8, asphere |
| 15 | -46.6544 | 0.01 | 1.56732 / 42.8 | element 9 |
| 16 | -46.6544 | 0.4 | 1.58387 / 30.9 | element 10 |
| 17 | 4.2324 | d17 | air |  |
| 18 | 18.7249 | 1.4197 | 1.52996 / 55.8 | element 11, asphere |
| 19 | -29.557 | d19 | air | asphere |
| 20 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 1.31901E-05 | 3.03104E-08 | 2.39305E-09 | -1.6514E-10 | 3.00698E-12 | -1.79574E-14 |
| 6 | 0 | -1.18465E-04 | 2.04281E-06 | -4.24046E-06 | 1.04803E-06 | -8.7587E-08 | 2.75614E-09 |
| 14 | 0 | -2.81173E-03 | -1.57291E-04 | 4.03746E-06 | -2.73995E-06 | 0 | 0 |
| 18 | 0 | 3.72212E-04 | 1.77316E-06 | -1.07881E-06 | 3.05834E-08 | 0 | 0 |
| 19 | 0 | 7.11115E-04 | -3.57053E-05 | 5.92606E-08 | 1.72177E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5506 | mm | 0.0222 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49543 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.3049 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 14.3299 | mm | 0.0573 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.46289 | mm | 0.00716 | printed | TABLE-US-00020 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.1093 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 37.065 | mm | 0.148 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.45682 | mm | 0.0185 | printed | TABLE-US-00020 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 5.9559 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
