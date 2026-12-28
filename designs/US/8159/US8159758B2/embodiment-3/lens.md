# Zoom lens, 9 elements, 5.13 to 49.19 mm, f/2.79 to 6.08

- lens: US8159758B2/embodiment-3
- source: US8159758B2
- example: Numerical Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 49.19
- f_number: 2.79 to 6.08
- half_field_deg: 34.2 to 4.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.13 to 49.19 mm at
f/2.79 to 6.08, with a half field of 34.2 to 4.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 2.79 | 34.2 | 0.4 | 18.23 | 5.81 | 2.47 |
| 2 | 20.25 | 4.34 | 10.8 | 12.91 | 2.37 | 3.74 | 11.81 |
| 3 | 49.19 | 6.08 | 4.5 | 27.01 | 1.17 | 21.81 | 4.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.862 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | 19.232 | 3.1 | 1.59282 / 68.6 | element 2 |
| 3 | 106.625 | d3 | air |  |
| 4 | 75.801 | 0.7 | 1.883 / 40.8 | element 3 |
| 5 | 7.289 | 2.84 | air |  |
| 6 | -18.934 | 0.55 | 1.76753 / 49.3 | element 4 |
| 7 | 27.562 | 0.23 | air | asphere |
| 8 | 12.089 | 1.4 | 2.00178 / 19.3 | element 5, asphere |
| 9 | 49.934 | d9 | air |  |
| 10 | infinity | -0.35 | air | stop |
| 11 | 7.83 | 2.1 | 1.59201 / 67 | element 6, asphere |
| 12 | -16.38 | 0.2 | air | asphere |
| 13 | 4.207 | 1.4 | 1.60311 / 60.6 | element 7 |
| 14 | 7.573 | 0.5 | 2.00069 / 25.5 | element 8 |
| 15 | 3.471 | d15 | air |  |
| 16 | 15.4 | 1.75 | 1.6968 / 55.5 | element 9 |
| 17 | 79.588 | d17 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 1.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -46.2874 | 1.76212E-05 | 1.92866E-06 | 3.85142E-09 | 0 |
| 8 | -1.23639 | -1.90246E-04 | 4.39423E-06 | -2.05897E-08 | -6.2135E-10 |
| 11 | -1.58151 | -2.8959E-05 | -5.61142E-06 | 0 | 0 |
| 12 | -16.0851 | -3.76595E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.14 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 20.25 | mm | 0.081 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 13.48 | mm | 0.0539 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 49.19 | mm | 0.197 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.82 | mm | 0.0246 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 5.87889): printed BF 5.82 is the table sum (d17 + plate/n +
  1.34); the paraxial focus of the rounded table is at 5.879.
