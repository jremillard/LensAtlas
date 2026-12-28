# Zoom lens, 7 elements, 4.12 to 19.4 mm, f/2.88 to 6.08

- lens: US8665528B2/example-5
- source: US8665528B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.12 to 19.4
- f_number: 2.88 to 6.08
- half_field_deg: 39.61 to 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 7 aspheric surfaces. The focal length is 4.12 to 19.4 mm at f/2.88
to 6.08, with a half field of 39.61 to 11.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.12 | 2.88 | 39.61 | 14.04 | 3.84 | 2.58 | 0.5 | 0.518041 |
| 2 | 11.79 | 5.14 | 18.2 | 2.83 | 13.84 | 1.87 | 1 | 0.527473 |
| 3 | 19.4 | 6.08 | 11.3 | 0.46 | 23.84 | 1.17 | 1.51 | 0.541187 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 93.993 | 0.7 | 1.883 / 40.8 | element 1, asphere |
| 2 | 4.791 | 1.94 | air | asphere |
| 3 | 8.772 | 1.55 | 2.14352 / 17.8 | element 2 |
| 4 | 14.64 | d4 | air |  |
| 5 | 4.591 | 2.5 | 1.85135 / 40.1 | element 3, asphere |
| 6 | -34.92 | 0.5 | 1.80518 / 25.5 | element 4 |
| 7 | 3.579 | 0.63 | air |  |
| 8 | 9.086 | 1.3 | 1.55332 / 71.7 | element 5, asphere |
| 9 | -9.839 | 0.46 | air | asphere |
| 10 | infinity | d10 | air | stop |
| 11 | 22.267 | 1.4 | 1.58313 / 59.5 | element 6, asphere |
| 12 | -59.189 | d12 | air | asphere |
| 13 | 50 | 1 | 1.51633 / 64.1 | element 7 |
| 14 | -50 | d14 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 171.859 | -1.64078E-04 | 2.06163E-07 | 4.27964E-08 | -6.21705E-11 | -1.14345E-11 | 0 |
| 2 | -1.14617 | 4.28021E-04 | -4.99773E-06 | 1.14281E-07 | 1.1417E-08 | -2.52677E-10 | 6.97497E-13 |
| 5 | -1.12886 | 9.44942E-04 | -3.83783E-06 | 1.38766E-06 | 0 | 0 | 0 |
| 8 | -14.6489 | 1.40536E-03 | -5.22821E-05 | -4.25627E-05 | 0 | 0 | 0 |
| 9 | 4.23754 | -5.39069E-04 | 2.65822E-05 | -4.24268E-05 | -2.01686E-11 | 0 | 0 |
| 11 | -3.80856 | 6.85871E-04 | -1.6645E-05 | 2.03099E-07 | 3.89238E-09 | 4.75889E-10 | 0 |
| 12 | -293.401 | 7.21385E-04 | -1.02932E-05 | -8.49219E-08 | 0 | 9.35952E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.12 | mm | 0.0165 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.61 deg, position 1 | 3.41 | mm | 0.0682 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.79 | mm | 0.0472 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.2 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.4 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0097 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.3 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 0.518041): printed BF 0.53, paraxial focus 0.518.
- **Doubtful values** `ih_1` (calculated 2.95035), `ih_3` (calculated 3.96247): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.541187): printed BF 0.53, paraxial focus 0.541.
