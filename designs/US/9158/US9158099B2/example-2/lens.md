# Zoom lens, 12 elements, 4.55 to 104.86 mm, f/3.03 to 6.64

- lens: US9158099B2/example-2
- source: US9158099B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 104.86
- f_number: 3.03 to 6.64
- half_field_deg: 43.93 to 2.08
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 12 elements and 5 aspheric surfaces. The focal length is 4.55 to 104.86 mm at f/3.03
to 6.64, with a half field of 43.93 to 2.08 degrees. The table gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.03 | 43.93 | 0.25 | 18.54 | 1.92 | 1.77 | 4.83 |
| 2 | 21.86 | 5.09 | 9.6 | 11.03 | 5.7 | 5 | 8.63 | 3.05 |
| 3 | 104.86 | 6.64 | 2.08 | 22.62 | 0.1 | 4.45 | 14.67 | 1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.567 | 0.8 | 1.90366 / 31.32 | element 1 |
| 2 | 22.034 | 0.1 | air |  |
| 3 | 21.741 | 3.27 | 1.497 / 81.54 | element 2 |
| 4 | -192.34 | 0.1 | air |  |
| 5 | 20.25 | 2.12 | 1.497 / 81.54 | element 3 |
| 6 | 59.103 | d6 | air |  |
| 7 | 58.251 | 0.4 | 2.001 / 29.13 | element 4 |
| 8 | 7.218 | 2.61 | air |  |
| 9 | -8.657 | 0.5 | 1.72903 / 54.04 | element 5, asphere |
| 10 | 14.174 | 0.1 | air |  |
| 11 | 12.028 | 1.54 | 2.103 / 18.05 | element 6 |
| 12 | -439.898 | d12 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 5.858 | 2.23 | 1.59201 / 67.02 | element 7, asphere |
| 15 | -23.759 | 0.21 | air | asphere |
| 16 | 12.131 | 1.65 | 1.57135 / 52.95 | element 8 |
| 17 | -22.447 | 0.3 | 1.91082 / 35.25 | element 9 |
| 18 | 4.526 | 0.14 | air |  |
| 19 | 4.919 | 1.96 | 1.5311 / 55.91 | element 10 |
| 20 | -9.008 | d20 | air |  |
| 21 | -39.25 | 0.4 | 1.72916 / 54.68 | element 11 |
| 22 | 6.719 | d22 | air |  |
| 23 | 106.839 | 2 | 1.72903 / 54.04 | element 12 |
| 24 | -11.187 | d24 | air | asphere |
| 25 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | 1.57145E-04 | 4.11375E-06 |
| 12 | 0 | 1.76543E-04 | 2.42062E-06 |
| 14 | 0 | -3.04061E-04 | 2.75626E-06 |
| 15 | 0 | 6.78578E-04 | 2.819E-06 |
| 24 | 0 | 2.19744E-04 | -2.04406E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 21.86 | mm | 0.0874 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 104.86 | mm | 0.419 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
