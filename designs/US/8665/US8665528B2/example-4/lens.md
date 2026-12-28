# Zoom lens, 6 elements, 3.78 to 19.4 mm, f/2.88 to 6.08

- lens: US8665528B2/example-4
- source: US8665528B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.78 to 19.4
- f_number: 2.88 to 6.08
- half_field_deg: 42.09 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 6 elements and 7 aspheric surfaces. The focal length is 3.78 to 19.4 mm at f/2.88
to 6.08, with a half field of 42.09 to 11.3 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.78 | 2.88 | 42.09 | 13.1 | 3.95 | 3.09 | 0.776477 |
| 2 | 11.59 | 5.14 | 18.48 | 2.48 | 13.99 | 3.1 | 0.798871 |
| 3 | 19.4 | 6.08 | 11.3 | 0.42 | 24.03 | 3.12 | 0.809294 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.211 | 0.7 | 2.03972 / 40.4 | element 1, asphere |
| 2 | 4.701 | 1.62 | air | asphere |
| 3 | 7.481 | 1.32 | 2.10205 / 16.8 | element 2 |
| 4 | 12.108 | d4 | air |  |
| 5 | 4.48 | 2.09 | 1.85135 / 40.1 | element 3, asphere |
| 6 | -17.619 | 0.47 | 1.80518 / 25.5 | element 4 |
| 7 | 3.782 | 0.55 | air |  |
| 8 | 14.413 | 1.27 | 1.55332 / 71.7 | element 5, asphere |
| 9 | -7.155 | 0.19 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 40.761 | 1.4 | 1.58313 / 59.5 | element 6, asphere |
| 12 | -18.847 | d12 | air | asphere |
| 13 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 17.9697 | 4.65889E-05 | -8.87048E-07 | 1.54431E-08 | -9.71293E-10 | 5.50899E-12 | 0 |
| 2 | -0.921491 | 6.51932E-04 | 4.5925E-06 | 2.94972E-07 | 1.1417E-08 | -7.75143E-10 | 6.97497E-13 |
| 5 | -0.659728 | 2.15749E-04 | -1.96571E-05 | -8.66399E-07 | 0 | 3.51503E-09 | 0 |
| 8 | -9.11569 | -1.84052E-03 | 2.67416E-04 | -1.87259E-05 | 0 | 0 | 0 |
| 9 | 4.02986 | -6.15745E-04 | 2.13941E-04 | -2.15824E-05 | -1.1925E-08 | 0 | 0 |
| 11 | -138.433 | 5.53869E-04 | -5.26681E-05 | 3.16059E-06 | 0 | -9.8169E-10 | 0 |
| 12 | 14.4537 | 7.69116E-04 | -3.03137E-05 | 2.5815E-06 | 0 | 9.35952E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.78 | mm | 0.0151 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.77 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.09 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 11.59 | mm | 0.0464 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.77 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.48 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.77 | mm | 0.0097 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.3 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.776477): printed BF 0.77, paraxial focus 0.776 (rounding).
- **Doubtful values** `ih_1` (calculated 3.00221), `ih_3` (calculated 3.98241): the printed height
  is that without distortion.
- **Doubtful value** `bf_2` (calculated 0.798871): printed constant BF 0.77, paraxial focus 0.799.
- **Doubtful value** `bf_3` (calculated 0.809294): printed constant BF 0.77, paraxial focus 0.809.
