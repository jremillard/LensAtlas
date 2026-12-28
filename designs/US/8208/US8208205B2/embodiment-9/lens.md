# Zoom lens, 5 elements, 6.68 to 18.95 mm, f/3.31 to 5.76

- lens: US8208205B2/embodiment-9
- source: US8208205B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 18.95
- f_number: 3.31 to 5.76
- half_field_deg: 30.12 to 11.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.68 to 18.95 mm at f/3.31
to 5.76, with a half field of 30.12 to 11.56 degrees. The table gives 3 positions.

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
| 1 | 6.68 | 3.31 | 30.12 | 13.96 | 10.76 | 0.985004 |
| 2 | 12.82 | 4.53 | 16.82 | 3.86 | 15.44 | 0.988683 |
| 3 | 18.95 | 5.76 | 11.56 | 0.3 | 20.12 | 0.994133 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.465 | 1 | 1.85135 / 40.1 | element 1 |
| 2 | 8.69 | 1.8 | air | asphere |
| 3 | 17.014 | 1.5 | 1.84666 / 23.8 | element 2 |
| 4 | -130.205 | d4 | air |  |
| 5 | 5.388 | 2 | 1.59201 / 67 | element 3, stop, asphere |
| 6 | -9.087 | 0.3 | air | asphere |
| 7 | -4.695 | 0.8 | 1.51633 / 64.1 | element 4 |
| 8 | -5.288 | 0.1 | air |  |
| 9 | 17.629 | 0.5 | 1.80486 / 24.7 | element 5 |
| 10 | 6.292 | d10 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.371092 | -3.62957E-04 | 7.04205E-06 | -5.85284E-07 | 1.10575E-08 |
| 5 | 0 | -9.28525E-04 | -2.57481E-05 | -1.41762E-05 | 5.24145E-07 |
| 6 | 0 | -1.26401E-03 | -8.51305E-05 | 0 | 0 |
| 10 | 0 | 1.87968E-03 | 1.27564E-04 | -2.86218E-06 | -4.5082E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.68 | mm | 0.0267 | printed | TABLE-US-00009 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.12 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.82 | mm | 0.0513 | printed | TABLE-US-00009 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.98 | mm | 0.00641 | printed | TABLE-US-00009 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.82 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 18.95 | mm | 0.0758 | printed | TABLE-US-00009 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.98 | mm | 0.00947 | printed | TABLE-US-00009 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.56 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `ih_1` (calculated 3.3564), `ih_2` (calculated 3.78262): the printed height is
  that without distortion.
- **Doubtful values** `bf_2` (calculated 0.988683), `bf_3` (calculated 0.994133): one BF (0.98)
  printed for all positions; the table gives 0.989-0.994.
