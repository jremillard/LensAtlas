# Zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.94 to 6

- lens: US8085478B2/embodiment-1
- source: US8085478B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 20.85
- f_number: 2.94 to 6
- half_field_deg: 37.59 to 10.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 4.43 to 20.85 mm
at f/2.94 to 6, with a half field of 37.59 to 10.53 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.43 | 2.94 | 37.59 | 13 | 3.47 | 4.19 |
| 2 | 10.97 | 5.14 | 19.46 | 3.3 | 11.31 | 3.88 |
| 3 | 20.85 | 6 | 10.53 | 0.17 | 22.59 | 3.42 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.05 | 1.84954 / 40.1 | element 1 |
| 2 | 5.155 | 1.23 | air | asphere |
| 3 | 7.963 | 1.7 | 1.94595 / 18 | element 2 |
| 4 | 15.503 | d4 | air |  |
| 5 | 3.83 | 1.7 | 1.84954 / 40.1 | element 3, asphere |
| 6 | 35.088 | 0.5 | 1.80518 / 25.4 | element 4 |
| 7 | 3.228 | 0.8 | air |  |
| 8 | 11.664 | 0.5 | 1.69895 / 30.1 | element 5 |
| 9 | 5.759 | 2 | 1.7725 / 49.6 | element 6 |
| 10 | -22.085 | 0.5 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 19.146 | 1.42 | 1.6968 / 55.5 | element 7 |
| 13 | -56.741 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.67969 | 9.52304E-04 | -6.12005E-06 | 1.59433E-07 | -1.36767E-09 | 0 |
| 5 | -1.15224 | 1.76183E-03 | 3.52146E-05 | 1.84936E-06 | -6.49465E-08 | 1E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4.19 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.59 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.97 | mm | 0.0439 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 3.88 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 19.46 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.85 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.42 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.53 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.99514), `ih_2` (calculated 3.76553): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.47755): printed BF 3.42 against paraxial focus 3.478 of
  the printed (rounded) table.
