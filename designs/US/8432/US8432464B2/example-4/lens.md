# Zoom lens, 12 elements, 4.52 to 47.51 mm, f/4.19 to 6.84

- lens: US8432464B2/example-4
- source: US8432464B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52 to 47.51
- f_number: 4.19 to 6.84
- half_field_deg: 43.06 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system for image pickup apparatus".
It has 12 elements and 8 aspheric surfaces. The focal length is 4.52 to 47.51 mm at f/4.19 to 6.84,
with a half field of 43.06 to 4.17 degrees. The table gives 3 positions.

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
| 1 | 4.52 | 4.19 | 43.065 | 0.5 | 12.01 | 4.36 | 9.56 | 3.13 |
| 2 | 20.66 | 5.8 | 9.37 | 8.37 | 4.14 | 0.35 | 9.04 | 7.67 |
| 3 | 47.51 | 6.84 | 4.165 | 11.51 | 1 | 1.8 | 1.98 | 13.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.518 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 11.428 | 2.7 | air | asphere |
| 3 | infinity | 11.97 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 19.605 | 3 | 1.497 / 81.54 | element 2, asphere |
| 6 | -15.158 | 0.2 | air | asphere |
| 7 | 38.855 | 2.3 | 1.72916 / 54.68 | element 3 |
| 8 | -38.503 | d8 | air |  |
| 9 | -13.098 | 0.4 | 1.80139 / 45.45 | element 4, asphere |
| 10 | 6.964 | 1.48 | air | asphere |
| 11 | -14.105 | 0.5 | 2.0182 / 28.03 | element 5 |
| 12 | 9.045 | 1.72 | 1.94362 / 17.55 | element 6 |
| 13 | -14.75 | d13 | air |  |
| 14 | infinity | 0.9 | air | stop |
| 15 | 6.851 | 1.45 | 1.497 / 81.54 | element 7, asphere |
| 16 | 15.699 | d16 | air |  |
| 17 | 125.536 | 3.83 | 1.497 / 81.54 | element 8 |
| 18 | -9.42 | 0.5 | 1.99165 / 26.93 | element 9 |
| 19 | -40.393 | 0.2 | air |  |
| 20 | 21.383 | 2.6 | 1.5318 / 56 | element 10, asphere |
| 21 | -7.973 | d21 | air | asphere |
| 22 | 14.105 | 1.1 | 1.90259 / 32.5 | element 11 |
| 23 | 5.168 | d23 | air |  |
| 24 | 11.884 | 2.83 | 1.497 / 81.6 | element 12 |
| 25 | -11.931 | 0.15 | air |  |
| 26 | infinity | 0.42 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.51633 / 64.1 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -4.467 | 4.03959E-04 | -1.70441E-06 | 1.72129E-08 |
| 5 | -3 | -8.21321E-05 | 9.69689E-07 | -1.25272E-08 |
| 6 | 1.464 | 3.35955E-05 | 9.19573E-07 | -4.97736E-09 |
| 9 | 0 | 2.86004E-04 | 0 | 0 |
| 10 | 0 | -7.24011E-04 | 3.64235E-06 | 0 |
| 15 | 0 | -3.3459E-04 | -4.78611E-06 | 0 |
| 20 | 0 | -4.11171E-04 | 0 | 0 |
| 21 | 0 | 2.42732E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.25 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.065 deg, position 1 | 3.59 | mm | 0.0718 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 20.66 | mm | 0.0826 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.25 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 47.51 | mm | 0.19 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.25 | mm | 0.0238 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_1` (calculated 1.26088), `bf_2` (calculated 1.28128), `bf_3` (calculated
  1.32377): printed BF 1.25 equals the table's last spaces in air, but the paraxial focus of the
  printed table lies 0.15-0.3 behind it.
