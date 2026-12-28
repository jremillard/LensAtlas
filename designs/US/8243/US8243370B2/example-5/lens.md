# Zoom lens, 9 elements, 6.17 to 21 mm, f/2.06 to 5.23

- lens: US8243370B2/example-5
- source: US8243370B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.17 to 21
- f_number: 2.06 to 5.23
- half_field_deg: 33.72 to 12.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus". It has
9 elements and 5 aspheric surfaces. The focal length is 6.17 to 21 mm at f/2.06 to 5.23, with a half
field of 33.72 to 12.43 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d17 | d19 |
|---|---|---|---|---|---|---|
| 1 | 6.17 | 2.06 | 33.72 | 15.03 | 3.95 | 3.43 |
| 2 | 13.58 | 3.68 | 18.82 | 4.97 | 13.64 | 3.4 |
| 3 | 21 | 5.23 | 12.43 | 2 | 23.32 | 3.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -89214.415 | 1.5 | 1.84954 / 40.1 | element 1, asphere |
| 2 | 6.276 | 2.9 | air | asphere |
| 3 | 12.15 | 1.8 | 1.94595 / 18 | element 2 |
| 4 | 22.683 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | infinity | 0.4 | air |  |
| 7 | 8.872 | 2.5 | 1.84954 / 40.1 | element 3, asphere |
| 8 | -2370.177 | 0.15 | air | asphere |
| 9 | 6.886 | 1.9 | 1.7725 / 49.6 | element 4 |
| 10 | -85.722 | 0.5 | 2.00069 / 25.5 | element 5 |
| 11 | 5.26 | 1 | air |  |
| 12 | 22.227 | 1.5 | 1.62299 / 58.2 | element 6 |
| 13 | -10 | 0.5 | 1.65844 / 50.9 | element 7 |
| 14 | 7.424 | 1.01 | air |  |
| 15 | 7.771 | 1.82 | 1.58313 / 59.4 | element 8 |
| 16 | -59.848 | 0.2 | air | asphere |
| 17 | infinity | d17 | air |  |
| 18 | 17.34 | 1.8 | 1.60311 / 60.6 | element 9 |
| 19 | 400 | d19 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -754512000 | -5.27895E-05 | 1.81338E-06 | -1.88246E-08 | -6.84842E-12 |
| 2 | -2.29361 | 7.28531E-04 | -8.38169E-06 | 2.59226E-07 | -4.31878E-09 |
| 7 | -0.337129 | -2.42071E-05 | 2.11081E-06 | -6.5487E-08 | 2.35287E-09 |
| 8 | 252686 | 2.2881E-05 | 3.61428E-06 | -1.31477E-07 | 3.73915E-09 |
| 16 | -222.899 | 2.65127E-04 | 7.29414E-06 | 8.89745E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.17 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.72 deg, position 1 | 4.12 | mm | 0.0824 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 13.58 | mm | 0.0543 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.82 deg, position 2 | 4.63 | mm | 0.0926 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.43 deg, position 3 | 4.63 | mm | 0.0926 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 3.70984), `ih_2` (calculated 4.51703): the printed height
  is that without distortion.
