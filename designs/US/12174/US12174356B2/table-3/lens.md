# Zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.53 to 6.5

- lens: US12174356B2/table-3
- source: US12174356B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.53 to 43.65
- f_number: 4.53 to 6.5
- half_field_deg: 33.78 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image capturing apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 18.53 to 43.65
mm at f/4.53 to 6.5, with a half field of 33.78 to 17.38 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d15 |
|---|---|---|---|---|---|
| 1 | 18.53 | 4.53 | 33.78 | 32.32 | 29.45 |
| 2 | 30 | 5.43 | 24.48 | 11.91 | 38.6 |
| 3 | 43.65 | 6.5 | 17.38 | 1.6 | 49.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.854 | 1 | 1.7725 / 49.6 | element 1 |
| 2 | 14.573 | 7.47 | air |  |
| 3 | -1000 | 1.7 | 1.5311 / 55.9 | element 2, asphere |
| 4 | 45.253 | 0.4 | air | asphere |
| 5 | 42.41 | 2.16 | 1.85478 / 24.8 | element 3 |
| 6 | 140.853 | d6 | air |  |
| 7 | 128.816 | 1.73 | 1.6779 / 55.3 | element 4 |
| 8 | -46.174 | 1 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | 15.569 | 2.03 | 1.883 / 40.8 | element 5 |
| 11 | 134.614 | 1.58 | air |  |
| 12 | -133.172 | 0.7 | 1.84666 / 23.8 | element 6 |
| 13 | 17.103 | 6.54 | air |  |
| 14 | -181.303 | 2.43 | 1.5311 / 55.9 | element 7, asphere |
| 15 | -26.048 | d15 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.42036E-04 | 6.81082E-07 | -1.27645E-09 | -2.59087E-12 |
| 4 | 0 | -1.5447E-04 | 8.17822E-07 | -2.40245E-09 | 7.64264E-13 |
| 14 | 0 | 3.90803E-05 | 2.26763E-06 | -3.71828E-08 | 5.18172E-10 |
| 15 | 0 | 6.95347E-05 | 1.53424E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.53 | mm | 0.0741 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.45 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.78 deg, position 1 | 12.4 | mm | 0.248 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 30 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 38.6 | mm | 0.154 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.48 deg, position 2 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 43.65 | mm | 0.175 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.5 | mm | 0.198 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.38 deg, position 3 | 13.66 | mm | 0.273 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
- **Doubtful values** `ih_1` (calculated 11.119), `ih_2` (calculated 13.3027): the printed height is
  that without distortion.
