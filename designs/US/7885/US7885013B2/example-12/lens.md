# Zoom lens, 9 elements, 5.1 to 49.31 mm, f/3.25 to 6

- lens: US7885013B2/example-12
- source: US7885013B2
- example: Example 12, TABLE-US-00012 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 49.31
- f_number: 3.25 to 6
- half_field_deg: 40.24 to 4.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.31 mm at f/3.25
to 6, with a half field of 40.24 to 4.47 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.25 | 40.24 | 0.18 | 16 | 0.04 | 2.84 | 4.14 |
| 2 | 8.74 | 4.1 | 23.815 | 3.38 | 11.81 | 0.16 | 7.46 | 3.62 |
| 3 | 15.79 | 4.89 | 13.48 | 8.19 | 8.28 | 0.26 | 11.29 | 3.63 |
| 4 | 28.13 | 5.55 | 7.735 | 12.78 | 5.55 | 0.25 | 14.52 | 3.45 |
| 5 | 49.31 | 6 | 4.475 | 16.12 | 1.8 | 0.27 | 16.42 | 3.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.764 | 0.8 | 2.10225 / 16.79 | element 1 |
| 2 | 19.124 | 3.62 | 1.76802 / 49.24 | element 2 |
| 3 | -179.186 | d3 | air | asphere |
| 4 | -285.754 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.075 | 2.43 | air | asphere |
| 6 | -181.865 | 1.66 | 2.10225 / 16.79 | element 4 |
| 7 | -18.046 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 37.195 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.451 | 2.54 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -22.369 | d11 | air | asphere |
| 12 | 5.367 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 44.307 | 0.59 | 2.0033 / 28.27 | element 8 |
| 14 | 3.586 | d14 | air |  |
| 15 | 27.914 | 3.24 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -15.386 | d16 | air | asphere |
| 17 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.40763E-06 | -4.51297E-09 | -1.21322E-10 | 8.60726E-13 |
| 4 | 9.661 | -9.35774E-05 | 1.71199E-06 | 2.91403E-09 | -1.86109E-10 |
| 5 | 0.42 | -2.83857E-05 | 4.80878E-06 | -5.87642E-07 | 1.5266E-08 |
| 8 | -1.493 | -3.6928E-04 | 2.246E-06 | 1.60947E-08 | -6.38051E-09 |
| 10 | 1.063 | -1.24122E-03 | -3.06956E-05 | -3.12274E-06 | -4.08825E-08 |
| 11 | -4.382 | 6.02183E-04 | 2.88488E-05 | -4.06429E-06 | 6.22236E-07 |
| 15 | 0 | 7.41118E-05 | -2.05696E-06 | 0 | 0 |
| 16 | 0 | 1.27914E-04 | -3.62263E-06 | 2.93175E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.24 deg, position 1 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| f_2 | focal length | position 2 | 8.74 | mm | 0.035 | printed | TABLE-US-00012 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.08 | mm | 0.0203 | printed | TABLE-US-00012 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 23.815 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| f_3 | focal length | position 3 | 15.79 | mm | 0.0632 | printed | TABLE-US-00012 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.08 | mm | 0.0203 | printed | TABLE-US-00012 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 13.48 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| f_4 | focal length | position 4 | 28.13 | mm | 0.113 | printed | TABLE-US-00012 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.91 | mm | 0.0196 | printed | TABLE-US-00012 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 7.735 deg, position 4 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |
| f_5 | focal length | position 5 | 49.31 | mm | 0.197 | printed | TABLE-US-00012 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.65 | mm | 0.0247 | printed | TABLE-US-00012 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 4.475 deg, position 5 | 3.88 | mm | 0.0776 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `bf_2` (calculated 5.10144), `bf_4` (calculated 4.93421): printed BF differs
  from the paraxial focus of the printed spaces by up to 0.07 mm (printed BF equals the sum of the
  image-side spaces, lens file matches the table).
