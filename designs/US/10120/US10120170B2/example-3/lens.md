# Zoom lens, 12 elements, 9.06 to 35.7 mm, f/1.85 to 2.88

- lens: US10120170B2/example-3
- source: US10120170B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.06 to 35.7
- f_number: 1.85 to 2.88
- half_field_deg: 35.52 to 12.46
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 9.06 to 35.7 mm
at f/1.85 to 2.88, with a half field of 35.52 to 12.46 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d10 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 9.06 | 1.85 | 35.52 | 0.37 | 12.59 | 5.1 | 1.94 | 2.03 | 5.63 |
| 2 | 15.73 | 2.54 | 25.94 | 4.13 | 2.95 | 5.98 | 3.04 | 3.48 | 8.46 |
| 3 | 35.7 | 2.88 | 12.46 | 14.63 | 0.7 | 0.94 | 8.33 | 5.09 | 6.94 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.934 | 0.85 | 1.94595 / 18 | element 1 |
| 2 | 22.698 | 3.67 | 1.8042 / 46.5 | element 2 |
| 3 | 348.686 | d3 | air |  |
| 4 | 175.944 | 0.67 | 1.7725 / 49.6 | element 3 |
| 5 | 9.254 | 4.41 | air |  |
| 6 | -21.749 | 0.4 | 1.76802 / 49.2 | element 4, asphere |
| 7 | 63.771 | 0.1 | air |  |
| 8 | 25.588 | 1.26 | 1.95906 / 17.5 | element 5 |
| 9 | 168.719 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 14.229 | 2.65 | 1.76802 / 49.2 | element 6, asphere |
| 12 | -55.682 | 0.1 | air | asphere |
| 13 | 11.636 | 2.75 | 1.83481 / 42.7 | element 7 |
| 14 | 133.91 | 0.45 | 1.85478 / 24.8 | element 8 |
| 15 | 7.809 | 6.72 | air |  |
| 16 | 22.304 | 3.06 | 1.497 / 81.5 | element 9 |
| 17 | -11.703 | 0.5 | 1.83481 / 42.7 | element 10 |
| 18 | -14.998 | d18 | air |  |
| 19 | -17.579 | 0.4 | 1.61405 / 55 | element 11 |
| 20 | 97.749 | d20 | air | asphere |
| 21 | 14.27 | 3.26 | 1.59522 / 67.7 | element 12 |
| 22 | 49.886 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.78427E-05 | 2.76169E-07 | -1.51025E-08 | 1.40169E-10 |
| 11 | 0 | -4.64998E-05 | 8.46809E-08 | 0 | 0 |
| 12 | 0 | 1.88687E-05 | 3.63173E-07 | -4.92636E-09 | 4.58148E-11 |
| 20 | 0 | 7.29286E-05 | -8.35581E-08 | -9.38328E-09 | 7.56034E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5.63 | mm | 0.0225 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 35.52 deg, position 1 | 6.47 | mm | 0.129 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 15.73 | mm | 0.0629 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.46 | mm | 0.0338 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.94 deg, position 2 | 7.65 | mm | 0.153 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 35.7 | mm | 0.143 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 6.94 | mm | 0.0278 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.46 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 5.56249), `ih_2` (calculated 7.08658): the printed height
  is that without distortion.
