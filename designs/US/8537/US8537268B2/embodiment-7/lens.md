# Zoom lens, 10 elements, 5.272 to 12.369 mm, f/2.07 to 2.84

- lens: US8537268B2/embodiment-7
- source: US8537268B2
- example: Embodiment 7, TABLE-US-00020 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.272 to 12.369
- f_number: 2.07 to 2.84
- half_field_deg: 45.46 to 21.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 10 elements and 4 aspheric surfaces. The focal length is 5.272 to 12.369 mm at f/2.07 to
2.84, with a half field of 45.46 to 21.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2717 | 2.07088 | 45.4638 | 21.1433 | 5.1978 | 4.3071 | 3.6857 | 0.882937 |
| 2 | 8.0449 | 2.39329 | 31.6197 | 9.0882 | 4.5253 | 5.6179 | 5.1275 | 0.879159 |
| 3 | 12.3686 | 2.84225 | 21.2139 | 1.5 | 3 | 7.3043 | 7.7238 | 0.87183 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.432 | 2.3 | 1.68966 / 53 | element 1 |
| 2 | 7.309 | 4.127 | air | asphere |
| 3 | 12.668 | 2.2 | 1.92286 / 20.9 | element 2 |
| 4 | 16.837 | d4 | air |  |
| 5 | 11.367 | 2.119 | 1.80359 / 40.8 | element 3, asphere |
| 6 | -22.154 | 0.005 | 1.56732 / 42.8 | element 4 |
| 7 | -22.154 | 0.5 | 1.8061 / 33.3 | element 5 |
| 8 | 14.158 | d8 | air |  |
| 9 | infinity | 0.3 | air | stop |
| 10 | 9.52 | 2.65 | 1.68863 / 52.8 | element 6, asphere |
| 11 | -90.068 | 0.485 | air |  |
| 12 | 11.276 | 1.495 | 1.83481 / 42.7 | element 7 |
| 13 | -21.348 | 0.005 | 1.56732 / 42.8 | element 8 |
| 14 | -21.348 | 0.4 | 1.72825 / 28.3 | element 9 |
| 15 | 5.843 | d15 | air |  |
| 16 | 12.759 | 2.441 | 1.60602 / 57.4 | element 10 |
| 17 | 281.13 | d17 | air | asphere |
| 18 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -2.26824 | 5.43364E-04 | -3.63781E-06 | 3.76202E-08 | -1.54277E-10 | 0 |
| 5 | 2.52789 | -2.27749E-04 | -7.29711E-06 | 1.70633E-07 | -8.51234E-09 | 0 |
| 10 | -0.079835 | -2.36469E-04 | 8.10456E-06 | -7.93887E-07 | 2.43425E-08 | 0 |
| 17 | 0 | 1.92768E-05 | 1.34964E-05 | -1.53164E-06 | 7.61713E-08 | -1.4695E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2717 | mm | 0.0211 | printed | TABLE-US-00020 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.88294 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.4638 deg, position 1 | 4.625 | mm | 0.0925 | printed | TABLE-US-00020 or the text next to it |
| f_2 | focal length | position 2 | 8.0449 | mm | 0.0322 | printed | TABLE-US-00020 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.87916 | mm | 0.006 | printed | TABLE-US-00020 or the text next to it |
| f_3 | focal length | position 3 | 12.3686 | mm | 0.0495 | printed | TABLE-US-00020 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.87183 | mm | 0.00618 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
