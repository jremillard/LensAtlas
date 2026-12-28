# Zoom lens, 16 elements, 3.71 to 315 mm, f/3.3 to 7.5

- lens: US9453992B2/example-4
- source: US9453992B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.71 to 315
- f_number: 3.3 to 7.5
- half_field_deg: 40.59 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and imaging apparatus including the
same". It has 16 elements and 2 aspheric surfaces. The focal length is 3.71 to 315 mm at f/3.3 to
7.5, with a half field of 40.59 to 0.7 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d15 | d16 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.71 | 3.3 | 40.59 | 0.75 | 31.13 | 12.18 | 4.47 | 8.53 |
| 2 | 15.15 | 4.99 | 14.35 | 16.91 | 10.06 | 1.5 | 11.16 | 23.18 |
| 3 | 315 | 7.5 | 0.7 | 69.67 | 0.3 | 0.3 | 38.33 | 6.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100.073 | 1.45 | 1.91082 / 35.3 | element 1 |
| 2 | 56.672 | 5.5 | 1.497 / 81.5 | element 2 |
| 3 | 1441.561 | 0.05 | air |  |
| 4 | 57.631 | 3.9 | 1.43875 / 94.9 | element 3 |
| 5 | 236.5 | 0.05 | air |  |
| 6 | 71.936 | 3 | 1.497 / 81.5 | element 4 |
| 7 | 194.066 | d7 | air |  |
| 8 | 187.88 | 0.75 | 1.883 / 40.8 | element 5 |
| 9 | 8.024 | 3.96 | air |  |
| 10 | 106.399 | 0.6 | 1.804 / 46.6 | element 6 |
| 11 | 20.589 | 1.82 | air |  |
| 12 | -37.45 | 0.6 | 1.91082 / 35.3 | element 7 |
| 13 | 52.631 | 0.1 | air |  |
| 14 | 20.058 | 2 | 1.95906 / 17.5 | element 8 |
| 15 | -186.477 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.985 | 2.75 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -288.356 | 1.74 | air | asphere |
| 19 | 17.201 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 10.727 | 0.33 | air |  |
| 21 | 15.506 | 0.6 | 2.0033 / 28.3 | element 11 |
| 22 | 10.364 | 2.4 | 1.497 / 81.5 | element 12 |
| 23 | -16.071 | 2.4 | air |  |
| 24 | 169.261 | 0.5 | 1.7859 / 44.2 | element 13 |
| 25 | 11 | 1.05 | 1.69895 / 30.1 | element 14 |
| 26 | 19.568 | d26 | air |  |
| 27 | 20.884 | 3 | 1.51823 / 58.9 | element 15 |
| 28 | -15.203 | 0.5 | 2.00069 / 25.5 | element 16 |
| 29 | -24.317 | d29 | air |  |
| 30 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 31 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | -3.72856 | 2.42049E-04 | -3.92848E-06 |
| 18 | 0 | 3.47054E-05 | -2.32073E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.71 | mm | 0.0148 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.56 | mm | 0.0382 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 24.21 | mm | 0.0968 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 315 | mm | 1.26 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 7.53 | mm | 0.158 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
