# Miniature camera lens, 4 elements, 2.88 mm, f/2.2

- lens: US9223062B2/example-5
- source: US9223062B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.2
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.88 mm at f/2.2, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.455 | 0.61 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -4.328 | 0.031 | air | 2 in the patent, asphere |
| 4 | -9.705 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 2.871 | 0.437 | air | 4 in the patent, asphere |
| 6 | -3.165 | 0.888 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.678 | 0.03 | air | 6 in the patent, asphere |
| 8 | 4.064 | 0.422 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.596 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.472 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.157 | -6.351E-02 | -4.379E-02 | -2.378E-01 | 4.615E-01 | -6.83E-01 | 0 | 0 |
| 3 | 0 | 4.848E-01 | -2.684E+00 | 5.826E+00 | -6.834E+00 | 3.224E+00 | 0 | 0 |
| 4 | 0 | 5.703E-01 | -2.792E+00 | 5.872E+00 | -6.501E+00 | 3.138E+00 | 0 | 0 |
| 5 | 1.36 | 2.537E-01 | -5.809E-01 | 9.179E-01 | -6.186E-01 | 2.143E-01 | 0 | 0 |
| 6 | 0.7227 | 1.181E-01 | -3.648E-01 | 6.721E-01 | -1.175E+00 | 1.604E+00 | -1.283E+00 | 4.503E-01 |
| 7 | -4.253 | -1.972E-01 | 8.729E-02 | -6.462E-03 | 6.426E-03 | -5.422E-02 | 7.625E-02 | -2.608E-02 |
| 8 | 0 | -3.183E-01 | 1.132E-01 | 6.646E-03 | -5.149E-03 | -2.787E-03 | 1.372E-03 | -1.617E-04 |
| 9 | -4.978 | -1.654E-01 | 1.035E-01 | -5.109E-02 | 1.654E-02 | -3.221E-03 | 3.157E-04 | -9.87E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.1 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
