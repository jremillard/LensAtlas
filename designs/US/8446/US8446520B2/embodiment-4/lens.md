# Zoom lens, 8 elements, 5.271 to 12.369 mm, f/2.07 to 2.9

- lens: US8446520B2/embodiment-4
- source: US8446520B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.271 to 12.369
- f_number: 2.07 to 2.9
- half_field_deg: 41.67 to 21.14
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 4 aspheric surfaces. The focal length is 5.271 to 12.369 mm at f/2.07 to 2.9,
with a half field of 41.67 to 21.14 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.271 | 2.07093 | 41.6744 | 20.6756 | 4.5413 | 4.3151 | 3.9262 | 0.885868 |
| 2 | 8.0458 | 2.41762 | 30.6121 | 9.1296 | 4.0383 | 5.9535 | 5.2407 | 0.882548 |
| 3 | 12.3688 | 2.90325 | 21.1415 | 1.5 | 3 | 7.9915 | 7.8248 | 0.870725 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 180 | 1.85 | 1.68966 / 53 | element 1 |
| 2 | 7.084 | 4.513 | air | asphere |
| 3 | 13.824 | 2.2 | 1.92286 / 20.9 | element 2 |
| 4 | 19.672 | d4 | air |  |
| 5 | 10.578 | 1.978 | 1.8047 / 41 | element 3, asphere |
| 6 | 100 | 0.5 | 1.7552 / 27.5 | element 4 |
| 7 | 12.659 | d7 | air |  |
| 8 | infinity | 0.3 | air | stop |
| 9 | 10.495 | 2.484 | 1.68863 / 52.8 | element 5, asphere |
| 10 | -61.255 | 0.654 | air |  |
| 11 | 11.539 | 1.461 | 1.835 / 43 | element 6 |
| 12 | -24.348 | 0.4 | 1.72825 / 28.3 | element 7 |
| 13 | 6.093 | d13 | air |  |
| 14 | 13.018 | 2.25 | 1.60602 / 57.4 | element 8 |
| 15 | 120.996 | d15 | air | asphere |
| 16 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.81575 | 4.07E-04 | -1.69323E-06 | 1.55354E-08 | -6.73938E-11 | 0 |
| 5 | 2.34407 | -2.77129E-04 | -8.78661E-06 | 1.99478E-07 | -1.20026E-08 | 0 |
| 9 | 0.0552606 | -2.18084E-04 | 5.79842E-06 | -5.60474E-07 | 1.65403E-08 | 0 |
| 15 | 0 | 5.1597E-05 | 9.83168E-06 | -1.34794E-06 | 7.28423E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.271 | mm | 0.0211 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88586 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.6744 deg, position 1 | 4.163 | mm | 0.0833 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 8.0458 | mm | 0.0322 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.88254 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 30.6121 deg, position 2 | 4.487 | mm | 0.0897 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 12.3688 | mm | 0.0495 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87072 | mm | 0.00618 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 21.1415 deg, position 3 | 4.625 | mm | 0.0925 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
