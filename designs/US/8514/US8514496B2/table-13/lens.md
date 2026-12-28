# Zoom lens, 14 elements, 18.6 to 130.98 mm, f/3.6 to 5.76

- lens: US8514496B2/table-13
- source: US8514496B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.6 to 130.98
- f_number: 3.6 to 5.76
- half_field_deg: 38.66 to 6.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "High zoom-ratio zoom lens
system". It has 14 elements and 2 aspheric surfaces. The focal length is 18.6 to 130.98 mm at f/3.6
to 5.76, with a half field of 38.66 to 6.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.6 | 38.66 | 2.317 | 18.258 | 7.992 | 38.306391 |
| 2 | 69.99 | 5.15 | 11.17 | 32.134 | 6.382 | 2.505 | 62.12846 |
| 3 | 130.98 | 5.76 | 6.05 | 42.712 | 1.903 | 2 | 71.485829 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144 | 1.8 | 1.84666 / 23.8 | element 1 |
| 2 | 57.6 | 7.73 | 1.56384 / 60.8 | element 2 |
| 3 | -800 | 0.15 | air |  |
| 4 | 50.63 | 5.06 | 1.8042 / 46.5 | element 3 |
| 5 | 157.605 | d5 | air |  |
| 6 | 254.957 | 0.2 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 139 | 1.25 | 1.83481 / 42.7 | element 5 |
| 8 | 12.181 | 5.43 | air |  |
| 9 | -37.68 | 1.22 | 1.883 / 40.8 | element 6 |
| 10 | 48.983 | 0.53 | air |  |
| 11 | 28.598 | 3.75 | 1.84666 / 23.8 | element 7 |
| 12 | -28.598 | 0.65 | air |  |
| 13 | -19.783 | 1.25 | 1.7725 / 49.6 | element 8 |
| 14 | -152.239 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 51.387 | 2.4 | 1.48749 / 70.4 | element 9 |
| 17 | -51.387 | 0.63 | air |  |
| 18 | 27 | 3.84 | 1.48749 / 70.4 | element 10 |
| 19 | -167.481 | 0.7 | air |  |
| 20 | -36.572 | 1.3 | 1.60562 / 43.7 | element 11 |
| 21 | 330 | d21 | air |  |
| 22 | 17.929 | 4.72 | 1.4586 / 90.2 | element 12 |
| 23 | -46.238 | 1.96 | air |  |
| 24 | -136.11 | 1.2 | 1.79952 / 42.2 | element 13 |
| 25 | 12.448 | 4.56 | 1.58313 / 59.5 | element 14 |
| 26 | -64.421 | d26 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.523E-05 | -7.489E-08 | 1.938E-10 | -8.848E-14 |
| 26 | 0 | 4.032E-05 | 9.33E-08 | 7.805E-10 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.307 | mm | 0.153 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.66 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 69.99 | mm | 0.28 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 62.13 | mm | 0.249 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.17 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 130.98 | mm | 0.524 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.489 | mm | 0.286 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.05 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants, aspheric terms.
