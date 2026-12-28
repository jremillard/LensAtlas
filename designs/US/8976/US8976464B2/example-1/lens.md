# Miniature camera lens, 4 elements, 2.22 mm, f/2.2

- lens: US8976464B2/example-1
- source: US8976464B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.22
- f_number: 2.2
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.22 mm at f/2.2, with a half field of 33.7 degrees.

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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop in the patent, stop |
| 2 | 1.494 | 0.46 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -1.8 | 0.056 | air | 2 in the patent, asphere |
| 4 | -6.835 | 0.245 | 1.6355 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 1.844 | 0.344 | air | 4 in the patent, asphere |
| 6 | -1.174 | 0.452 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.546 | 0.027 | air | 6 in the patent, asphere |
| 8 | 1.298 | 0.355 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.525 | 0.25 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.915 | -1.722E-01 | -2.179E-01 | -7.109E-01 | -3.264E+00 | 1.27E+00 | 0 | 0 |
| 3 | -46.79 | 2.681E-02 | -3.856E+00 | 8.818E+00 | -7.419E+00 | 0 | 0 | 0 |
| 4 | 0 | 1.11E+00 | -9.832E+00 | 2.256E+01 | -1.399E+01 | -3.179E+00 | 0 | 0 |
| 5 | -21.81 | 1.173E+00 | -6.008E+00 | 1.3E+01 | -1.325E+01 | 5.704E+00 | 0 | 0 |
| 6 | 0.9196 | 1.389E+00 | -1.553E+00 | 2.174E+00 | -3.533E+00 | 3.279E+00 | 0 | 0 |
| 7 | -4.38 | -5.917E-01 | 2.724E+00 | -4.441E+00 | 3.866E+00 | -1.305E+00 | 1.101E-01 | 0 |
| 8 | 0 | -7.938E-01 | 1.197E+00 | -1.688E+00 | 1.149E+00 | -2.825E-01 | 0 | 0 |
| 9 | -5.69 | -3.358E-01 | 4.557E-01 | -5.128E-01 | 2.408E-01 | 1.835E-02 | -5.966E-02 | 1.621E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.22 | mm | 0.00888 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.7 deg | 1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
