# Zoom lens, 8 elements, 4.207 to 21.123 mm, f/2.91 to 6.12

- lens: US8004772B2/table-2
- source: US8004772B2
- example: Table 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.207 to 21.123
- f_number: 2.91 to 6.12
- half_field_deg: 46.16 to 10.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 6 aspheric surfaces. The focal length is 4.207 to 21.123 mm at f/2.91 to 6.12,
with a half field of 46.16 to 10.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 4.2071 | 2.90782 | 46.1595 | 14.376 | 1.7728 | 3.8761 | 0.421411 |
| 2 | 10.2045 | 5.0238 | 20.5403 | 4.3 | 9.7004 | 2.8581 | 0.379865 |
| 3 | 21.1228 | 6.11771 | 10.1174 | 0.2 | 21.4167 | 2.6724 | 0.407516 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.923 | 1.06 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 5.445 | 1.732 | air | asphere |
| 3 | 9.226 | 1.98 | 1.99537 / 20.7 | element 2, asphere |
| 4 | 17.36 | d4 | air |  |
| 5 | 4.949 | 1.559 | 1.80434 / 40.8 | element 3, asphere |
| 6 | 117.925 | 0.153 | air |  |
| 7 | 13.152 | 1.05 | 1.72916 / 54.7 | element 4 |
| 8 | -21.475 | 0.01 | 1.56732 / 42.8 | element 5 |
| 9 | -21.475 | 0.4 | 1.76182 / 26.6 | element 6 |
| 10 | 3.748 | 0.583 | air |  |
| 11 | 22.339 | 1.015 | 1.6968 / 55.5 | element 7 |
| 12 | -19.41 | 0.4 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -116.084 | 1.407 | 1.68863 / 52.8 | element 8, asphere |
| 15 | -12.096 | d15 | air | asphere |
| 16 | infinity | 0.28 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.5 | air |  |
| 18 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.0066E-06 | 1.42786E-06 | -2.21841E-08 | 4.62309E-11 | 0 | 0 |
| 2 | -1.50376 | 9.16971E-04 | 9.94477E-06 | -3.6957E-06 | 2.88772E-07 | -9.37503E-09 | 1.08167E-10 |
| 3 | 0 | 1.33735E-04 | 8.26828E-06 | -2.36263E-06 | 1.72041E-07 | -5.39358E-09 | 6.14991E-11 |
| 5 | 0 | -7.21745E-04 | -2.78703E-06 | -1.01123E-05 | 2.41573E-06 | -3.1827E-07 | 1.76444E-08 |
| 14 | 0 | 3.84582E-04 | -4.88167E-05 | 2.35198E-06 | 4.74331E-08 | -3.53285E-09 | 0 |
| 15 | 0 | 5.69667E-04 | -3.94E-05 | 1.79407E-06 | 3.36301E-08 | -2.29056E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2071 | mm | 0.0168 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.42136 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.1595 deg, position 1 | 3.8 | mm | 0.076 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 10.2045 | mm | 0.0408 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.37974 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 21.1228 | mm | 0.0845 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.40715 | mm | 0.0106 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `ih_1` (no ray gets through): printed image height (constant for all positions)
  is the sensor half diagonal; at the wide-angle limit it does not match the printed half angle
  through the real distortion (positions 2 and 3 do match).
