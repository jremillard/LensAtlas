# Zoom lens, 5 elements, 4.7 to 27.2 mm, f/3.6 to 6.6

- lens: US8670184B2/table-13
- source: US8670184B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.7 to 27.2
- f_number: 3.6 to 6.6
- half_field_deg: 39.6 to 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system and electronic imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.7 to 27.2
mm at f/3.6 to 6.6, with a half field of 39.6 to 8.6 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.7 | 3.6 | 39.6 | 19.413 | 3.063 | 3.894 | 0.5894 |
| 2 | 11.99 | 5.8 | 18 | 5.425 | 11.621 | 3.771 | 0.584163 |
| 3 | 27.2 | 6.6 | 8.6 | 0.67 | 28.999 | 2.35 | 0.589307 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -40.448 | 0.65 | 1.76802 / 49.2 | element 1, asphere |
| 2 | 6.825 | 1.66 | air | asphere |
| 3 | 10.108 | 2.18 | 1.63548 / 23.9 | element 2, asphere |
| 4 | 43.316 | d4 | air | asphere |
| 5 | infinity | 0.55 | air | stop |
| 6 | 5.221 | 2.25 | 1.4971 / 81.6 | element 3, asphere |
| 7 | -10.653 | 0.05 | air | asphere |
| 8 | 6.94 | 1.83 | 1.63548 / 23.9 | element 4, asphere |
| 9 | 3.14 | d9 | air | asphere |
| 10 | 24 | 1.9 | 1.54358 / 55.7 | element 5, asphere |
| 11 | -23.407 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.56 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.857E-04 | -1.785E-05 | 1.337E-07 | 0 |
| 2 | 0 | 1.245E-05 | 4.332E-05 | -2.496E-06 | 2.846E-08 |
| 3 | 0 | -8.584E-04 | 5.265E-05 | -2.358E-06 | 3.757E-08 |
| 4 | 0 | -5.578E-04 | 2.103E-05 | -1.279E-06 | 2.561E-08 |
| 6 | -3.086 | 2.039E-03 | 4.064E-06 | -6.349E-06 | 0 |
| 7 | 0 | 2.608E-03 | -2.719E-04 | 6.875E-06 | 0 |
| 8 | 0 | -3.757E-04 | -1.586E-05 | -2.524E-05 | 1.921E-06 |
| 9 | 0 | -4.773E-03 | 5.929E-04 | -1.468E-04 | 8.453E-06 |
| 10 | 0 | 7E-04 | -2.357E-05 | 9.282E-07 | 2.171E-09 |
| 11 | 0 | 9.883E-04 | -4.392E-05 | 1.502E-06 | 1.053E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6 deg, position 1 | 3.3 | mm | 0.066 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11.99 | mm | 0.048 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 18.0 deg, position 2 | 3.86 | mm | 0.0772 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 27.2 | mm | 0.109 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0136 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.6 deg, position 3 | 3.86 | mm | 0.0772 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_3` (calculated 4.06441): the printed height may be that of the image
  sensor, or a rounded field angle.
