# Camera lens, 14 elements, 35 mm, f/1.42

- lens: US12007538B2/example-1
- source: US12007538B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 1.42
- half_field_deg: 31.72
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus, and
image pickup system". It has 14 elements and 5 aspheric surfaces. The focal length is 35 mm at
f/1.42, with a half field of 31.72 degrees.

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
- Half field: 31.72 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.285 | 1.8 | 1.61602 / 61.9 | element 1 |
| 2 | 30 | 5.43 | air |  |
| 3 | 66.538 | 8.76 | 2.001 / 29.1 | element 2 |
| 4 | -99.347 | 1.5 | 1.63624 / 26.7 | element 3 |
| 5 | 103.44 | 5 | air |  |
| 6 | -96.421 | 1.5 | 1.58457 / 31.1 | element 4 |
| 7 | 91.325 | 5 | air |  |
| 8 | 72.037 | 5 | 1.77076 / 46.6 | element 5 |
| 9 | -415.399 | 5 | air |  |
| 10 | -36.664 | 2 | 1.61272 / 29.5 | element 6 |
| 11 | 52.878 | 8.7 | 1.72763 / 54.7 | element 7 |
| 12 | -48.216 | 5 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 29.908 | 8.16 | 1.7302 / 54.4 | element 8, asphere |
| 15 | -535.12 | 0.1 | air |  |
| 16 | 49.84 | 4.7 | 1.95906 / 17.5 | element 9 |
| 17 | -211.981 | 1.5 | 1.86326 / 22.1 | element 10 |
| 18 | 30 | 11.84 | air | asphere |
| 19 | -23.761 | 1.5 | 1.72387 / 25.6 | element 11 |
| 20 | -196.275 | 0.1 | air |  |
| 21 | 107.513 | 6.54 | 1.79872 / 42.7 | element 12, asphere |
| 22 | -24.651 | 2 | air | asphere |
| 23 | -44.747 | 4.45 | 1.44023 / 89.7 | element 13 |
| 24 | -22.869 | 0.53 | air |  |
| 25 | -32.794 | 1.5 | 2.001 / 29.1 | element 14, asphere |
| 26 | -200 | 11.56 | air |  |
| 27 | infinity | 1.6 | 1.51633 / 64.1 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | 2.12947E-06 | -8.16034E-10 | 3.35328E-12 | -1.4507E-14 |
| 18 | 0 | 1.2096E-05 | 1.61249E-08 | 1.56392E-10 | 0 |
| 21 | 0 | -2.86484E-06 | 3.12263E-08 | 0 | 0 |
| 22 | 0 | 1.48443E-05 | 6.99081E-09 | 9.72512E-11 | 0 |
| 25 | 0.906819 | -6.61308E-06 | -8.38243E-10 | -7.6171E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 13.62 | mm | 0.0545 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 31.72 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 22.4014): the printed height is that without distortion.
