# Zoom lens, 10 elements, 55.72 to 202.99 mm, f/5.19 to 7.28

- lens: US12645058B2/example-1
- source: US12645058B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 55.72 to 202.99
- f_number: 5.19 to 7.28
- half_field_deg: 13.77 to 3.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus and
image pickup system having the same". It has 10 elements and one aspheric surface. The focal length
is 55.72 to 202.99 mm at f/5.19 to 7.28, with a half field of 13.77 to 3.85 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 55.72 | 5.19 | 13.77 | 14.77 | 21.16 | 4.61 | 9.68 | 33.31 |
| 2 | 131.14 | 6.53 | 5.95 | 44.38 | 10.97 | 1.01 | 6.01 | 50.77 |
| 3 | 202.99 | 7.28 | 3.85 | 57.83 | 4.47 | 1 | 2.44 | 60.84 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.825 | 1.5 | 1.91082 / 35.2 | element 1 |
| 2 | 33.201 | 5.15 | 1.497 / 81.5 | element 2 |
| 3 | -334.892 | d3 | air |  |
| 4 | -49.993 | 0.8 | 1.7725 / 49.6 | element 3 |
| 5 | 14.423 | 2.23 | 2.0509 / 26.9 | element 4 |
| 6 | 27.415 | d6 | air |  |
| 7 | infinity | 0.38 | air | stop |
| 8 | 20.369 | 3.3 | 1.48749 / 70.2 | element 5 |
| 9 | -47.315 | 4.76 | air |  |
| 10 | -17.892 | 1 | 1.84666 / 23.9 | element 6 |
| 11 | -33.732 | d11 | air |  |
| 12 | 32.322 | 3.39 | 1.497 / 81.5 | element 7 |
| 13 | -19.312 | 0.82 | air |  |
| 14 | -26.496 | 1.9 | 1.5311 / 55.9 | element 8 |
| 15 | -34.445 | d15 | air | asphere |
| 16 | -218.57 | 1.5 | 1.89286 / 20.4 | element 9 |
| 17 | -34.943 | 0.7 | 1.7725 / 49.6 | element 10 |
| 18 | 23.223 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | 5.54876E-05 | 1.06102E-07 | -1.2823E-09 | 2.87863E-11 | -3.2325E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.72 | mm | 0.223 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 33.31 | mm | 0.133 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.77 deg, position 1 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 131.14 | mm | 0.525 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 50.77 | mm | 0.203 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 5.95 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 202.99 | mm | 0.812 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 60.84 | mm | 0.243 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 3.85 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_2` (calculated 14.1383), `ih_3` (calculated 14.1294): the printed height
  is that without distortion.
