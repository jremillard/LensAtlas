# Zoom lens, 12 elements, 4.51 to 47.47 mm, f/4.06 to 6.91

- lens: US8432464B2/example-5
- source: US8432464B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.51 to 47.47
- f_number: 4.06 to 6.91
- half_field_deg: 43.73 to 4.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system for image pickup apparatus".
It has 12 elements and 8 aspheric surfaces. The focal length is 4.51 to 47.47 mm at f/4.06 to 6.91,
with a half field of 43.73 to 4.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.51 | 4.06 | 43.73 | 0.5 | 12.01 | 5.57 | 9.2 | 3.1 |
| 2 | 20.64 | 6.43 | 9.37 | 8.06 | 4.45 | 0.72 | 9.11 | 8.05 |
| 3 | 47.47 | 6.91 | 4.12 | 11.51 | 1 | 1.81 | 2 | 14.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.398 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 11.375 | 2.73 | air | asphere |
| 3 | infinity | 11.97 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 17.538 | 3.1 | 1.497 / 81.54 | element 2, asphere |
| 6 | -16.212 | 0.2 | air | asphere |
| 7 | 54.024 | 2.2 | 1.72916 / 54.68 | element 3 |
| 8 | -31.666 | d8 | air |  |
| 9 | -15.838 | 0.4 | 1.76802 / 49.24 | element 4, asphere |
| 10 | 6.324 | 1.3 | air | asphere |
| 11 | -44.612 | 0.5 | 1.883 / 40.76 | element 5 |
| 12 | 9.045 | 1.72 | 1.94595 / 17.98 | element 6 |
| 13 | -253.761 | d13 | air |  |
| 14 | infinity | 0.6 | air | stop |
| 15 | 8.848 | 1.45 | 1.58313 / 59.38 | element 7, asphere |
| 16 | 20.952 | d16 | air |  |
| 17 | 17.087 | 2.92 | 1.497 / 81.54 | element 8 |
| 18 | -9.42 | 0.5 | 1.90366 / 31.32 | element 9 |
| 19 | 45.271 | 0.2 | air |  |
| 20 | 15.563 | 2.6 | 1.5318 / 56 | element 10, asphere |
| 21 | -7.16 | d21 | air | asphere |
| 22 | 24.424 | 1.1 | 1.90259 / 32.5 | element 11 |
| 23 | 6.259 | d23 | air |  |
| 24 | 10.011 | 2.83 | 1.53071 / 55.6 | element 12 |
| 25 | -21.389 | 0.15 | air |  |
| 26 | infinity | 0.42 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -4.467 | 3.98813E-04 | -1.9595E-06 | 2.03574E-08 |
| 5 | -3 | -6.56079E-05 | 2.46571E-07 | -1.38942E-09 |
| 6 | 0.972 | 2.46615E-05 | 1.53622E-07 | 2.91381E-10 |
| 9 | 0 | 3.2583E-05 | 0 | 0 |
| 10 | 0 | -7.11565E-04 | -1.51397E-05 | 0 |
| 15 | 0 | -1.68543E-04 | -5.0302E-06 | 0 |
| 20 | 0 | -4.30833E-04 | 0 | 0 |
| 21 | 0 | 3.3258E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.51 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.28 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.73 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.64 | mm | 0.0826 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.28 | mm | 0.0103 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 47.47 | mm | 0.19 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.28 | mm | 0.0237 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 1.28695), `bf_2` (calculated 1.25446): printed BF 1.28
  equals the table's last spaces in air, but the paraxial focus of the printed table lies 0.15-0.3
  behind it.
