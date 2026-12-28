# Zoom lens, 15 elements, 10.01 to 17.46 mm, f/4.12

- lens: US12360349B2/example-5
- source: US12360349B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.01 to 17.46
- f_number: 4.12
- half_field_deg: 62.21 to 51.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 15 elements and 3 aspheric surfaces. The focal length is 10.01 to 17.46 mm at
f/4.12, with a half field of 62.21 to 51.1 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d16 | d22 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 10.01 | 4.12 | 62.21 | 17.19 | 4.12 | 2.25 | 1.87 |
| 2 | 13.19 | 4.12 | 56.59 | 8.71 | 4.25 | 2.05 | 6.3 |
| 3 | 17.46 | 4.12 | 51.1 | 1.26 | 3.59 | 4.03 | 9.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 224.242 | 2.9 | 1.72916 / 54.7 | element 1, asphere |
| 2 | 36.428 | 6.51 | air | asphere |
| 3 | 33.747 | 1.4 | 1.883 / 40.8 | element 2 |
| 4 | 16.495 | 9.51 | air |  |
| 5 | 138.399 | 1.3 | 1.72916 / 54.7 | element 3 |
| 6 | 19.606 | 4.29 | air |  |
| 7 | -89.955 | 1.3 | 1.497 / 81.5 | element 4 |
| 8 | 23.079 | 0.2 | air |  |
| 9 | 22.235 | 5.09 | 1.6532 / 33.2 | element 5 |
| 10 | -83.621 | d10 | air |  |
| 11 | infinity | 1.23 | air | stop |
| 12 | 18.738 | 1 | 1.98612 / 16.5 | element 6 |
| 13 | 13.892 | 6.96 | 1.59061 / 62.5 | element 7 |
| 14 | -12.577 | 1 | 1.90043 / 37.4 | element 8 |
| 15 | 23.254 | 4.18 | 1.8081 / 22.8 | element 9 |
| 16 | -23.916 | d16 | air |  |
| 17 | 15.935 | 1.2 | 2.0509 / 26.9 | element 10 |
| 18 | 12.035 | 8.85 | 1.497 / 81.5 | element 11 |
| 19 | -114.197 | 0.15 | air |  |
| 20 | 30.9 | 1.2 | 1.95375 / 32.3 | element 12 |
| 21 | 12.473 | 8.19 | 1.43875 / 94.7 | element 13 |
| 22 | -29.081 | d22 | air |  |
| 23 | -16.893 | 1 | 1.72916 / 54.7 | element 14 |
| 24 | -25.855 | d24 | air |  |
| 25 | -26.052 | 1.5 | 1.7725 / 49.6 | element 15, asphere |
| 26 | -45.917 | 12.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.24565E-05 | 5.68163E-08 | -2.01033E-10 | 3.35836E-13 | -2.74725E-16 | 9.91063E-20 |
| 2 | -2.52394 | 1.78595E-05 | 2.50128E-08 | 6.71921E-10 | -3.64716E-12 | 7.84554E-15 | -5.3766E-18 |
| 25 | 0 | -4.43508E-05 | -2.47613E-07 | 1.39096E-09 | -1.53227E-11 | 3.30746E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.01 | mm | 0.04 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 62.21 deg, position 1 | 19 | mm | 0.38 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.19 | mm | 0.0528 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 12.36 | mm | 0.0494 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 56.59 deg, position 2 | 20 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 17.46 | mm | 0.0698 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 12.36 | mm | 0.0494 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 51.1 deg, position 3 | 21.64 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 16.9309), `ih_3` (calculated 24.4425): the printed height
  is that without distortion.
