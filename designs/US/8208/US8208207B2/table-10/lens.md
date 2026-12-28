# Zoom lens, 6 elements, 4.217 to 20.56 mm, f/3.6 to 5.95

- lens: US8208207B2/table-10
- source: US8208207B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.217 to 20.56
- f_number: 3.6 to 5.95
- half_field_deg: 49.5 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 9 aspheric
surfaces. The focal length is 4.217 to 20.56 mm at f/3.6 to 5.95, with a half field of 49.5 to 11.2
degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 4.217 | 3.6 | 49.5 | 13.68 | 2.851 | 2.424 |
| 2 | 9 | 5.283 | 24.5 | 5.373 | 7.6 | 2.535 |
| 3 | 20.56 | 5.95 | 11.2 | 1.48 | 19.574 | 1.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600 | 0.65 | 1.75501 / 51.2 | element 1, asphere |
| 2 | 4.806 | 1.485 | air | asphere |
| 3 | 6.75 | 1.428 | 1.82115 / 24.1 | element 2, asphere |
| 4 | 11.216 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.513 | 1.646 | 1.59201 / 67 | element 3, asphere |
| 7 | -15.784 | 0.07 | air | asphere |
| 8 | 3.881 | 1.031 | 1.58313 / 59.5 | element 4, asphere |
| 9 | 7.454 | 0.5 | 2.001 / 29.1 | element 5 |
| 10 | 2.817 | d10 | air |  |
| 11 | 221.402 | 1.436 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -10.303 | d12 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.51 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.589993 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.707E-04 | -1.525E-05 | 1.248E-08 | 2.667E-09 | 0 |
| 2 | 0 | -4.634E-04 | -2.122E-05 | 5.968E-06 | -3.274E-07 | 0 |
| 3 | 0 | -1.355E-03 | -4.641E-05 | 8.01E-06 | -2.566E-07 | 0 |
| 4 | 0 | -1.194E-03 | -3.615E-05 | 5.956E-06 | -2.016E-07 | 0 |
| 6 | 0 | -6.73E-04 | -2.225E-04 | 8.251E-06 | 0 | 0 |
| 7 | 0 | -1.562E-03 | 1.088E-04 | 0 | 0 | 0 |
| 8 | 0 | -2.957E-03 | 1.223E-04 | 9.61E-06 | 0 | 0 |
| 11 | 0 | 6.515E-04 | -1.064E-04 | 5.198E-06 | -2.419E-07 | 5.056E-09 |
| 12 | 0 | 1.279E-03 | -1.416E-04 | 5.339E-06 | -1.463E-07 | 2.063E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.217 | mm | 0.0169 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 49.5 deg, position 1 | 3.875 | mm | 0.0775 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 24.5 deg, position 2 | 3.875 | mm | 0.0775 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 20.56 | mm | 0.0822 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.2 deg, position 3 | 3.875 | mm | 0.0775 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0103 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `ih_1` (no ray gets through): no ray gets through at this field.
- **Doubtful value** `ih_2` (calculated 4.07612): printed Y = 3.875 at every position; the traced
  real chief ray at the printed half angle gives 4.08 (distortion).
- **Doubtful value** `ih_3` (calculated 4.06943): printed Y = 3.875 at every position; the traced
  real chief ray at the printed half angle gives 4.07 (distortion).
