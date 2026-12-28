# Zoom lens, 13 elements, 4 to 10.44 mm, f/1.6 to 2.2

- lens: US9964743B2/embodiment-1
- source: US9964743B2
- example: Numerical Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4 to 10.44
- f_number: 1.6 to 2.2
- half_field_deg: 36.87 to 16.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 13 elements and 3 aspheric surfaces. The focal length is 4 to 10.44 mm
at f/1.6 to 2.2, with a half field of 36.87 to 16.03 degrees. The table gives 4 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d21 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 4 | 1.6 | 36.87 | 0.58 | 39.42 | 10.64 | 7.61 |
| 2 | 41.23 | 2.8 | 4.16 | 25.47 | 7.44 | 7.79 | 17.55 |
| 3 | 152 | 4.9 | 1.13 | 31.69 | 1.8 | 22.56 | 2.2 |
| 4 | 10.44 | 2.2 | 16.03 | 13.02 | 20.3 | 12.47 | 12.45 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.482 | 1.25 | 1.85478 / 24.8 | element 1 |
| 2 | 38.084 | 4.58 | 1.497 / 81.5 | element 2 |
| 3 | 273.739 | 0.15 | air |  |
| 4 | 40.53 | 3.41 | 1.59522 / 67.7 | element 3 |
| 5 | 164.674 | 0.1 | air |  |
| 6 | 34.366 | 2.49 | 1.59522 / 67.7 | element 4 |
| 7 | 72.388 | d7 | air |  |
| 8 | 85.399 | 0.45 | 2.001 / 29.1 | element 5 |
| 9 | 7.562 | 4.01 | air |  |
| 10 | -30.399 | 0.4 | 1.91082 / 35.3 | element 6 |
| 11 | 24.397 | 0.12 | air |  |
| 12 | 14.948 | 3.33 | 1.95906 / 17.5 | element 7 |
| 13 | -20.844 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | 96.24 | d14 | air |  |
| 15 | infinity | 0.34 | air | stop |
| 16 | 12.978 | 2.83 | 1.58313 / 59.4 | element 9, asphere |
| 17 | 168.207 | 0.5 | air | asphere |
| 18 | 17.489 | 1.55 | 1.72916 / 54.7 | element 10 |
| 19 | 60.02 | 1.74 | air |  |
| 20 | 20.062 | 0.55 | 1.85478 / 24.8 | element 11 |
| 21 | 9.095 | d21 | air |  |
| 22 | 15.613 | 2.8 | 1.55332 / 71.7 | element 12, asphere |
| 23 | -13.944 | 0.5 | 1.85478 / 24.8 | element 13 |
| 24 | -21.413 | d24 | air |  |
| 25 | infinity | 1.44 | 1.515 / 70 |  |
| 26 | infinity | 3.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.267885 | -2.56132E-05 | -5.61175E-08 | -7.34706E-10 |
| 17 | -2 | 2.7608E-05 | -8.85679E-08 | 0 |
| 22 | -2.03476 | 2.60795E-05 | -8.48223E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.87 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 41.23 | mm | 0.165 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 22.3 | mm | 0.0892 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.16 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 152 | mm | 0.608 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.95 | mm | 0.076 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 1.13 deg, position 3 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 10.44 | mm | 0.0418 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 17.2 | mm | 0.0688 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 16.03 deg, position 4 | 3 | mm | 0.06 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 2.75213): the printed height is that without distortion.
