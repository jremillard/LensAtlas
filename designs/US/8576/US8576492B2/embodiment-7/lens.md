# Zoom lens, 9 elements, 4.657 to 22.051 mm, f/2.9 to 6.37

- lens: US8576492B2/embodiment-7
- source: US8576492B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.657 to 22.051
- f_number: 2.9 to 6.37
- half_field_deg: 41.92 to 9.86
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 4.657 to 22.051 mm at f/2.9 to 6.37,
with a half field of 41.92 to 9.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.657 | 2.90051 | 41.9158 | 14.8661 | 3.4705 | 1 | 0.800423 |
| 2 | 10.1335 | 4.56685 | 21.0653 | 4.7519 | 7.6218 | 2.8138 | 0.796853 |
| 3 | 22.0509 | 6.36731 | 9.8562 | 0.3 | 22.5087 | 1 | 0.790505 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 107.6193 | 0.3 | 1.8047 / 41 | element 1, asphere |
| 2 | 4.8003 | 2.2266 | air | asphere |
| 3 | 9.2319 | 1.3064 | 2.0196 / 21.5 | element 2 |
| 4 | 17.0249 | d4 | air |  |
| 5 | 6.1571 | 1.1082 | 1.8047 / 41 | element 3, asphere |
| 6 | 25.1425 | 0.15 | air |  |
| 7 | 4.8331 | 1.8086 | 1.497 / 81.6 | element 4 |
| 8 | 16.8091 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | 16.8091 | 0.3 | 1.84666 / 23.8 | element 6 |
| 10 | 3.5781 | 0.628 | air |  |
| 11 | 13.954 | 0.7 | 1.83481 / 42.7 | element 7 |
| 12 | -50.5907 | 0.448 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -81.1399 | 0.7617 | 1.487 / 70.4 | element 8 |
| 15 | -34.0296 | d15 | air |  |
| 16 | 33.7682 | 1.383 | 1.51845 / 70 | element 9 |
| 17 | -20.741 | 2 | air | asphere |
| 18 | infinity | 0.78 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 5.36509E-06 | -8.80525E-06 | 2.78793E-07 | -2.73007E-09 | 0 | 0 | 0 |
| 2 | -0.79072 | 1.73138E-04 | -2.18061E-05 | 1.60898E-06 | -1.17064E-07 | 5.04376E-09 | -9.09651E-11 | 3.70038E-13 |
| 5 | 0 | -2.13927E-04 | -2.25575E-05 | 7.30892E-06 | -1.49209E-06 | 1.43204E-07 | -5.34905E-09 | 0 |
| 17 | 0 | -2.79314E-04 | 1.31652E-04 | -1.4122E-05 | 6.77625E-07 | -1.21299E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.657 | mm | 0.0186 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.80055 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.9158 deg, position 1 | 3.7 | mm | 0.074 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 10.1335 | mm | 0.0405 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79714 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 21.0653 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 22.0509 | mm | 0.0882 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79138 | mm | 0.011 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.8562 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
