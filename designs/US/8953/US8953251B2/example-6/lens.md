# Zoom lens, 13 elements, 5.16 to 77.9 mm, f/3.21 to 5.77

- lens: US8953251B2/example-6
- source: US8953251B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.16 to 77.9
- f_number: 3.21 to 5.77
- half_field_deg: 33.18 to 2.85
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 13 elements and 4 aspheric surfaces. The focal length is 5.16 to 77.9 mm at
f/3.21 to 5.77, with a half field of 33.18 to 2.85 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d24 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 3.21 | 33.18 | 0.53 | 5.36 | 18 | 3.13 | 7.14 | 4.88 |
| 2 | 17.7 | 4.31 | 12.35 | 9.29 | 0.93 | 6.54 | 9.63 | 8.31 | 8.67 |
| 3 | 77.9 | 5.77 | 2.85 | 18.24 | 0.74 | 0.42 | 12.59 | 16.3 | 3.83 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.394 | 0.88 | 1.84666 / 23.9 | element 1 |
| 2 | 21.123 | 4.38 | 1.48749 / 70.2 | element 2 |
| 3 | -254.232 | 0.06 | air |  |
| 4 | 22.89 | 2.63 | 1.883 / 40.8 | element 3 |
| 5 | 139.584 | d5 | air |  |
| 6 | 306.573 | 0.81 | 1.85135 / 40.1 | element 4 |
| 7 | 6.295 | 3.63 | air | asphere |
| 8 | -11.818 | 0.5 | 1.883 / 40.8 | element 5 |
| 9 | 99.89 | 0.19 | air |  |
| 10 | 21.587 | 1.88 | 1.95906 / 17.5 | element 6 |
| 11 | -34.889 | d11 | air |  |
| 12 | infinity | 8.75 | 1.834 / 37.2 |  |
| 13 | infinity | 1.25 | air |  |
| 14 | -26.724 | 0.5 | 1.48749 / 70.2 | element 7 |
| 15 | -108.223 | d15 | air |  |
| 16 | 9.418 | 2.38 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -50.324 | 1 | air | asphere |
| 18 | infinity | 1.25 | air | stop |
| 19 | 9.604 | 0.63 | 1.90366 / 31.3 | element 9 |
| 20 | 7.027 | 1.88 | air |  |
| 21 | 45.352 | 3.63 | 1.58313 / 59.4 | element 10, asphere |
| 22 | -5.602 | 0.5 | 1.834 / 37.2 | element 11 |
| 23 | -12.961 | 0.75 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -66.081 | 0.5 | 1.7725 / 49.6 | element 12 |
| 26 | 34.275 | d26 | air |  |
| 27 | 17.206 | 2.63 | 1.48749 / 70.2 | element 13 |
| 28 | -27.674 | d28 | air |  |
| 29 | infinity | 0.38 | 1.51633 / 64.1 |  |
| 30 | infinity | 1.63 | air |  |
| 31 | infinity | 0.63 | 1.51633 / 64.1 |  |
| 32 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.0819995 | -7.55869E-05 | -2.98397E-06 | 1.29543E-07 | -3.02166E-09 |
| 16 | 0.230102 | -1.98424E-04 | 4.09245E-06 | -2.01826E-07 | -3.68361E-09 |
| 17 | 0 | -8.49659E-08 | 7.51034E-06 | -3.9767E-07 | 0 |
| 21 | 34.8251 | 1.01068E-04 | 5.65942E-06 | -1.69562E-07 | 5.90897E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.18 deg, position 1 | 3.37 | mm | 0.0674 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 17.7 | mm | 0.0708 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.35 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 77.9 | mm | 0.312 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.85 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.9931): the printed height is that without distortion.
- **Doubtful values** `bf_2` (calculated 0.424161), `bf_3` (calculated 0.350908): printed BF 0.50 is
  just the last tabulated spacing to the image plane, not a computed paraxial focus, which lies
  short of it at this position.
