# Zoom lens, 8 elements, 2.41 to 9.6 mm, f/1.24 to 2.44

- lens: US8988587B2/example-5
- source: US8988587B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.41 to 9.6
- f_number: 1.24 to 2.44
- half_field_deg: 78.67 to 17.88
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 8 elements and 2 aspheric surfaces. The focal length is 2.41 to 9.6 mm at f/1.24
to 2.44, with a half field of 78.67 to 17.88 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d7 | d11 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.41 | 1.24 | 78.67 | 27.02 | 12.27 | 1.22 | 2.98 | 1.22 |
| 2 | 3.27 | 1.35 | 54.36 | 16.26 | 10.94 | 1.19 | 4.33 | 1.22 |
| 3 | 9.6 | 2.44 | 17.88 | 3.83 | 1.21 | 1 | 14.24 | 1.24 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.587 | 1.05 | 1.883 / 40.8 | element 1 |
| 2 | 11.68 | 7.15 | air |  |
| 3 | -208.171 | 0.75 | 1.816 / 46.6 | element 2 |
| 4 | 11.507 | 3.05 | air |  |
| 5 | 14.924 | 2.13 | 2.10205 / 16.8 | element 3 |
| 6 | 23.246 | d6 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | 19.056 | 1.7 | 1.72903 / 54 | element 4, asphere |
| 9 | 48.713 | 0.23 | air | asphere |
| 10 | 12.724 | 2.93 | 1.83481 / 42.7 | element 5 |
| 11 | -141.755 | d11 | air |  |
| 12 | 15.966 | 0.7 | 2.10205 / 16.8 | element 6 |
| 13 | 7.916 | 1.43 | air |  |
| 14 | 41.686 | 1.54 | 1.6516 / 58.5 | element 7 |
| 15 | -17.827 | d15 | air |  |
| 16 | 62.66 | 0.93 | 1.755 / 52.3 | element 8 |
| 17 | -94.62 | d17 | air |  |
| 18 | infinity | 2.24 | 1.51633 / 64.1 |  |
| 19 | infinity | 3.45 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 8 | -7.20745 | -4.70154E-05 | -3.89672E-07 | 0 |
| 9 | 0 | -4.48156E-05 | -2.52365E-07 | 2.98682E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.41 | mm | 0.00964 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.16 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 3.27 | mm | 0.0131 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.16 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 9.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.18 | mm | 0.0247 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
