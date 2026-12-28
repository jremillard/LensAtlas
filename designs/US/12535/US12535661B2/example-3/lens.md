# Camera lens, 8 elements, 32.769 mm, f/1.3

- lens: US12535661B2/example-3
- source: US12535661B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 32.769
- f_number: 1.3
- half_field_deg: 33.43
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 8 elements and 4 aspheric surfaces. The focal length is 32.769 mm at f/1.3,
with a half field of 33.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -34.982 | 1.72 | 1.56732 / 42.8 | element 1 |
| 2 | -1471.329 | 0.26 | air |  |
| 3 | 32.035 | 4.31 | 2.001 / 29.1 | element 2 |
| 4 | 62.05 | 4.23 | air |  |
| 5 | infinity | -1.32 | air | stop |
| 6 | 39.41 | 6.35 | 1.76802 / 49.2 | element 3, asphere |
| 7 | -62.914 | 0.26 | air | asphere |
| 8 | 240.996 | 9.76 | 1.83481 / 42.7 | element 4 |
| 9 | -24.711 | 1.22 | 1.95906 / 17.5 | element 5 |
| 10 | 70.238 | 2.27 | air |  |
| 11 | -134.854 | 1.3 | 1.51742 / 52.4 | element 6 |
| 12 | 30.947 | 10.29 | 2.001 / 29.1 | element 7 |
| 13 | -79.769 | 8.91 | air |  |
| 14 | -52.288 | 3.17 | 1.5311 / 55.9 | element 8, asphere |
| 15 | 39.677 | 2.33 | air | asphere |
| 16 | infinity | 1.32 | 1.51633 / 64.1 |  |
| 17 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -6.13545E-06 | -1.44574E-09 | -1.47924E-11 | 0 | 0 |
| 7 | 0 | 8.86317E-06 | -8.16501E-09 | -3.29535E-12 | 0 | 0 |
| 14 | 0 | -2.05387E-04 | 6.74266E-07 | -8.45397E-10 | -3.06569E-12 | 9.44273E-15 |
| 15 | 0 | -1.54301E-04 | 6.03056E-07 | -1.54705E-09 | 2.25864E-12 | -1.37472E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 32.769 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.43 deg | 21.63 | mm | 0.433 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 19.9904): the printed height is that without distortion.
