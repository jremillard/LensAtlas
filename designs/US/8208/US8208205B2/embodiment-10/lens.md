# Zoom lens, 5 elements, 6.68 to 18.94 mm, f/3.45 to 5.76

- lens: US8208205B2/embodiment-10
- source: US8208205B2
- example: Numerical Embodiment 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.68 to 18.94
- f_number: 3.45 to 5.76
- half_field_deg: 30.12 to 11.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 5 elements and 4 aspheric surfaces. The focal length is 6.68 to 18.94 mm at f/3.45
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
| 1 | 6.68 | 3.45 | 30.12 | 13.5 | 11.1 | 0.979336 |
| 2 | 12.81 | 4.6 | 16.83 | 3.74 | 15.94 | 0.979919 |
| 3 | 18.94 | 5.76 | 11.56 | 0.3 | 20.79 | 0.961877 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.556 | 1 | 1.864 / 40.6 | element 1 |
| 2 | 8.264 | 1.76 | air | asphere |
| 3 | 15.902 | 1.5 | 1.84666 / 23.8 | element 2 |
| 4 | -180.043 | d4 | air |  |
| 5 | 5.605 | 2 | 1.55332 / 71.7 | element 3, stop, asphere |
| 6 | -8.013 | 0.38 | air | asphere |
| 7 | -3.938 | 0.8 | 1.48749 / 70.2 | element 4 |
| 8 | -4.36 | 0.1 | air |  |
| 9 | 23.118 | 0.5 | 1.80486 / 24.7 | element 5 |
| 10 | 7.603 | d10 | air | asphere |
| 11 | infinity | 1 | 1.51633 / 64.1 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.28936 | -2.75567E-05 | 1.10586E-05 | -7.89985E-07 | 1.97858E-08 |
| 5 | 0 | -1.21065E-03 | -2.98919E-05 | -2.4814E-05 | 1.37032E-06 |
| 6 | 0 | -1.94032E-03 | -1.16006E-04 | 0 | 0 |
| 10 | 0 | 2.05376E-03 | 9.54232E-05 | -2.57044E-08 | -8.48801E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.68 | mm | 0.0267 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 30.12 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 12.81 | mm | 0.0512 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.98 | mm | 0.00641 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 16.83 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 18.94 | mm | 0.0758 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.98 | mm | 0.00947 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.56 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, stop.
- **Doubtful values** `ih_1` (calculated 3.36812), `ih_2` (calculated 3.77715): the printed height
  is that without distortion.
- **Doubtful value** `bf_3` (calculated 0.961877): one BF (0.98) printed for all positions; the
  table gives 0.962.
