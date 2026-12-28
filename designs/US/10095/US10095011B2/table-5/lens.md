# Zoom lens, 18 elements, 16.52 to 48.5 mm, f/2.9

- lens: US10095011B2/table-5
- source: US10095011B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.52 to 48.5
- f_number: 2.9
- half_field_deg: 41.9 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by RICOH IMAGING COMPANY, LTD. from the patent "Zoom lens system". It has 18 elements
and 3 aspheric surfaces. The focal length is 16.52 to 48.5 mm at f/2.9, with a half field of 41.9 to
16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d15 | d22 | d32 |
|---|---|---|---|---|---|---|---|
| 1 | 16.52 | 2.9 | 41.9 | 2.861 | 20.951 | 7.37 | 37.499367 |
| 2 | 28.36 | 2.9 | 26.8 | 16.28 | 8.529 | 3.084 | 51.104983 |
| 3 | 48.5 | 2.9 | 16.3 | 30.92 | 1.1 | 0.84 | 68.261197 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 397.019 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 128.846 | 4.968 | 1.7725 / 49.6 | element 2 |
| 3 | 507.063 | 0.15 | air |  |
| 4 | 59.609 | 4.803 | 1.7725 / 49.6 | element 3 |
| 5 | 144.268 | d5 | air |  |
| 6 | 78.896 | 0.3 | 1.52972 / 42.7 | element 4, asphere |
| 7 | 51.774 | 1.2 | 1.883 / 40.8 | element 5 |
| 8 | 15.984 | 10.316 | air |  |
| 9 | -39.108 | 1 | 1.883 / 40.8 | element 6 |
| 10 | 71.025 | 0.373 | air |  |
| 11 | 47.578 | 4.77 | 1.65412 / 39.7 | element 7 |
| 12 | -31.603 | 1.857 | air |  |
| 13 | -18.783 | 1 | 1.72916 / 54.7 | element 8 |
| 14 | 99.397 | 3.391 | 1.84666 / 23.8 | element 9 |
| 15 | -45.536 | d15 | air |  |
| 16 | infinity | 1.5 | air | stop |
| 17 | 47.744 | 5.072 | 1.7725 / 49.5 | element 10 |
| 18 | -61.457 | 0.2 | air | asphere |
| 19 | 43.491 | 3.391 | 1.497 / 81.6 | element 11 |
| 20 | 342.454 | 2.88 | air |  |
| 21 | -37.052 | 1.2 | 1.883 / 40.8 | element 12 |
| 22 | 128.616 | d22 | air |  |
| 23 | 35.383 | 6.519 | 1.497 / 81.6 | element 13 |
| 24 | -44.178 | 2.299 | air |  |
| 25 | 508.586 | 2.5 | 1.84666 / 23.8 | element 14 |
| 26 | 62.757 | 0.641 | 1.52972 / 42.7 | element 15 |
| 27 | 510 | 2.176 | air | asphere |
| 28 | -61.318 | 1 | 1.90366 / 31.3 | element 16 |
| 29 | 86.905 | 5.9 | 1.497 / 81.6 | element 17 |
| 30 | -36.674 | 1 | air |  |
| 31 | -264.023 | 3.537 | 1.744 / 44.8 | element 18 |
| 32 | -40.029 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | 1.904E-05 | -3.615E-08 | 1.881E-10 | -5.309E-13 | 9.167E-16 |
| 18 | 0 | -1.221E-06 | 1.415E-09 | -1.562E-11 | 5.307E-14 | 0 |
| 27 | 0 | 2.695E-05 | 2.487E-09 | 6.51E-11 | -1.108E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.52 | mm | 0.0661 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.5 | mm | 0.15 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.9 deg, position 1 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.36 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.11 | mm | 0.204 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 26.8 deg, position 2 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 68.26 | mm | 0.273 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16.3 deg, position 3 | 14.24 | mm | 0.285 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
