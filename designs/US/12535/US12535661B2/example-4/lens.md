# Camera lens, 8 elements, 12.771 mm, f/1.3

- lens: US12535661B2/example-4
- source: US12535661B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.771
- f_number: 1.3
- half_field_deg: 32.06
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 8 elements and 4 aspheric surfaces. The focal length is 12.771 mm at f/1.3,
with a half field of 32.06 degrees.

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
- Half field: 32.06 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.944 | 0.6 | 1.56732 / 42.8 | element 1 |
| 2 | 64.073 | 0.1 | air |  |
| 3 | 10.234 | 1.24 | 2.001 / 29.1 | element 2 |
| 4 | 15.665 | 2.72 | air |  |
| 5 | infinity | -0.91 | air | stop |
| 6 | 13.321 | 2.38 | 1.85135 / 40.1 | element 3, asphere |
| 7 | -38.3 | 0.1 | air | asphere |
| 8 | 33.773 | 2.53 | 1.72916 / 54.7 | element 4 |
| 9 | -10.143 | 0.36 | 1.89286 / 20.4 | element 5 |
| 10 | 14 | 1.36 | air |  |
| 11 | -68.406 | 0.43 | 1.51742 / 52.4 | element 6 |
| 12 | 12.849 | 3.35 | 1.95375 / 32.3 | element 7 |
| 13 | -20.435 | 4.12 | air |  |
| 14 | 72.982 | 1.2 | 1.5311 / 55.9 | element 8, asphere |
| 15 | 9.258 | 1.12 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.62447E-04 | -5.91901E-07 | 4.11336E-08 | 0 | 0 |
| 7 | 0 | 1.05526E-04 | 1.2047E-07 | 3.93658E-08 | 0 | 0 |
| 14 | 0 | -3.92508E-03 | 8.56282E-05 | -6.61534E-07 | -4.48628E-09 | 0 |
| 15 | 0 | -3.19957E-03 | 7.24731E-05 | -1.35769E-06 | 1.87146E-08 | -1.3039E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.771 | mm | 0.0511 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.06 deg | 8 | mm | 0.16 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 7.58247): the printed height is that without distortion.
