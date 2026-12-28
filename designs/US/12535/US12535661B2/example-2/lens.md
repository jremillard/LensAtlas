# Camera lens, 7 elements, 12.399 mm, f/1.3

- lens: US12535661B2/example-2
- source: US12535661B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.399
- f_number: 1.3
- half_field_deg: 32.83
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 4 aspheric surfaces. The focal length is 12.399 mm at f/1.3,
with a half field of 32.83 degrees.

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
- Half field: 32.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.6 | 1 | 1.65412 / 39.7 | element 1 |
| 2 | 41.811 | 0.39 | air |  |
| 3 | 13.558 | 3.34 | 1.85135 / 40.1 | element 2, asphere |
| 4 | -17.486 | 2.58 | air | asphere |
| 5 | infinity | -0.16 | air | stop |
| 6 | 16.386 | 2.64 | 1.7725 / 49.6 | element 3 |
| 7 | -16.237 | 0.46 | 1.95906 / 17.5 | element 4 |
| 8 | 18.692 | 1.2 | air |  |
| 9 | 364.889 | 0.49 | 1.51742 / 52.4 | element 5 |
| 10 | 11.336 | 3.91 | 1.95375 / 32.3 | element 6 |
| 11 | -33.666 | 4.46 | air |  |
| 12 | -13.17 | 1.2 | 1.5311 / 55.9 | element 7, asphere |
| 13 | 23.204 | 0.79 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.35241E-04 | -8.30587E-07 | 1.456E-08 | 0 | 0 |
| 4 | 0 | 7.0483E-05 | -1.17794E-06 | 1.9058E-08 | 0 | 0 |
| 12 | 0 | -3.51146E-03 | 1.08913E-04 | -2.33209E-06 | 2.61924E-08 | -7.96411E-11 |
| 13 | 0 | -2.55539E-03 | 6.82893E-05 | -1.03255E-06 | 8.08461E-09 | -2.43705E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.399 | mm | 0.0496 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 32.83 deg | 8 | mm | 0.16 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 7.45542): the printed height is that without distortion.
