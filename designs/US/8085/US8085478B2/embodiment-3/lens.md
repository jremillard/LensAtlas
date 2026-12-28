# Zoom lens, 7 elements, 4.02 to 19.1 mm, f/2.73 to 6.06

- lens: US8085478B2/embodiment-3
- source: US8085478B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.02 to 19.1
- f_number: 2.73 to 6.06
- half_field_deg: 39.65 to 11.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.02 to 19.1 mm
at f/2.73 to 6.06, with a half field of 39.65 to 11.47 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.02 | 2.73 | 39.65 | 13.05 | 3.12 | 4 |
| 2 | 7.03 | 3.81 | 28.88 | 6.19 | 6.91 | 4.02 |
| 3 | 19.1 | 6.06 | 11.47 | 0.42 | 22.24 | 3.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.73 | 1.05 | 1.9 / 48 | element 1, asphere |
| 2 | 6.281 | 2.12 | air | asphere |
| 3 | 10.941 | 1.7 | 1.94595 / 18 | element 2 |
| 4 | 22.988 | d4 | air |  |
| 5 | 5.891 | 1.56 | 1.9 / 48 | element 3, asphere |
| 6 | 61.833 | 0.2 | air |  |
| 7 | 7.014 | 1.1 | 1.6968 / 55.5 | element 4 |
| 8 | 376.377 | 0.4 | 1.80518 / 25.4 | element 5 |
| 9 | 3.749 | 0.8 | air |  |
| 10 | 378.272 | 0.9 | 1.6968 / 55.5 | element 6 |
| 11 | -14.946 | 0.5 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 47.747 | 1.7 | 1.6935 / 53.2 | element 7, asphere |
| 14 | -16.572 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -256.017 | 9.66865E-05 | 1.8647E-06 | -5.59595E-08 | 3.31152E-10 |
| 2 | -2.50216 | 1.42822E-03 | -2.45712E-05 | 9.9426E-07 | -1.78646E-08 |
| 5 | -0.234319 | -3.16178E-04 | -6.5447E-06 | 7.77388E-07 | -4.10861E-08 |
| 13 | -659.795 | 3.95186E-04 | -3.30974E-05 | 1.21213E-06 | -1.8308E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.02 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.65 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 7.03 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 4.02 | mm | 0.0161 | printed | TABLE-US-00003 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 28.88 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.1 | mm | 0.0764 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 3.92 | mm | 0.0157 | printed | TABLE-US-00003 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.47 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_1` (calculated 2.89001), `ih_2` (calculated 3.66769): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 3.96752): printed BF 3.92 against paraxial focus 3.968 of
  the printed (rounded) table.
