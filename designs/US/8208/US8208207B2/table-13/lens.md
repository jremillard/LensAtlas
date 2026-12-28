# Zoom lens, 6 elements, 4.17 to 20.225 mm, f/3.6 to 5.95

- lens: US8208207B2/table-13
- source: US8208207B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.17 to 20.225
- f_number: 3.6 to 5.95
- half_field_deg: 50.7 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements and 10
aspheric surfaces. The focal length is 4.17 to 20.225 mm at f/3.6 to 5.95, with a half field of 50.7
to 11.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 4.17 | 3.6 | 50.7 | 14.268 | 2.111 | 1.65 |
| 2 | 11 | 6.104 | 20.2 | 3.665 | 3.687 | 5.812 |
| 3 | 20.225 | 5.95 | 11.7 | 1.081 | 11.533 | 8.912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.353 | 0.55 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.865 | 1.677 | air | asphere |
| 3 | 6.482 | 1.342 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 9.735 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.148 | 1.783 | 1.61881 / 63.8 | element 3, asphere |
| 7 | -48.578 | 0.1 | air | asphere |
| 8 | 7.329 | 1.511 | 1.497 / 81.6 | element 4 |
| 9 | 20.199 | 0.243 | air |  |
| 10 | -29.483 | 1.356 | 1.84666 / 23.8 | element 5, asphere |
| 11 | 6.131 | d11 | air | asphere |
| 12 | 10.034 | 1.511 | 1.54358 / 55.7 | element 6, asphere |
| 13 | 32.048 | d13 | air | asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.51 | air |  |
| 16 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.586891 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.287E-03 | -2.604E-05 | -9.489E-08 | 2.626E-09 |
| 2 | 0 | -3.539E-04 | 7.47E-06 | 6.516E-06 | -3.895E-07 |
| 3 | 0 | -2.042E-03 | -9.88E-05 | 7E-06 | -1.005E-07 |
| 4 | 0 | -1.6E-03 | -1.173E-04 | 8.707E-06 | -1.599E-07 |
| 6 | 0 | 3.148E-04 | 1.175E-04 | 0 | 0 |
| 7 | 0 | 2.336E-03 | 2.121E-04 | -2.756E-05 | 0 |
| 10 | 0 | 3.1E-03 | -3.532E-04 | -1.472E-04 | 0 |
| 11 | 0 | 7.141E-03 | -2.59E-05 | -9.649E-05 | 0 |
| 12 | 0 | -3.301E-05 | -3.063E-06 | 1.229E-07 | 0 |
| 13 | 0 | -1.472E-04 | -4.845E-06 | 2.396E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.17 | mm | 0.0167 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 50.7 deg, position 1 | 3.875 | mm | 0.0775 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.2 deg, position 2 | 3.875 | mm | 0.0775 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 20.225 | mm | 0.0809 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.7 deg, position 3 | 3.875 | mm | 0.0775 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0101 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses.
- **Doubtful value** `ih_1` (calculated 3.75599): the printed height may be that of the image
  sensor, or a rounded field angle.
- **Doubtful value** `ih_2` (calculated 4.00859): printed Y = 3.875 at every position; the traced
  real chief ray at the printed half angle gives 4.01 (distortion).
- **Doubtful value** `ih_3` (calculated 3.98532): printed Y = 3.875 at every position; the traced
  real chief ray at the printed half angle gives 3.99 (distortion).
