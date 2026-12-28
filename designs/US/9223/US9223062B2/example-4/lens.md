# Miniature camera lens, 4 elements, 2.88 mm, f/2.04

- lens: US9223062B2/example-4
- source: US9223062B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2.04
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.88 mm at f/2.04, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.486 | 0.638 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -4.093 | 0.03 | air | 2 in the patent, asphere |
| 4 | -8.068 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 3.033 | 0.466 | air | 4 in the patent, asphere |
| 6 | -3.469 | 0.855 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.682 | 0.03 | air | 6 in the patent, asphere |
| 8 | 3.449 | 0.4 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.578 | 0.4 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.473 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.329 | -6.962E-02 | -3.346E-02 | -1.967E-01 | 2.914E-01 | -4.165E-01 | 0 | 0 |
| 3 | 0 | 5.222E-01 | -2.66E+00 | 5.862E+00 | -6.693E+00 | 2.917E+00 | 0 | 0 |
| 4 | 0 | 5.915E-01 | -2.725E+00 | 5.931E+00 | -6.563E+00 | 2.915E+00 | 0 | 0 |
| 5 | -0.05936 | 2.378E-01 | -5.256E-01 | 8.844E-01 | -6.433E-01 | 2.135E-01 | 0 | 0 |
| 6 | -0.1915 | 1.235E-01 | -3.734E-01 | 6.56E-01 | -1.199E+00 | 1.638E+00 | -1.245E+00 | 4.009E-01 |
| 7 | -4.52 | -1.68E-01 | 4.095E-02 | 1.803E-02 | 2.599E-03 | -5.981E-02 | 7.548E-02 | -2.392E-02 |
| 8 | 0 | -3.32E-01 | 1.137E-01 | 7.181E-03 | -5.164E-03 | -2.816E-03 | 1.368E-03 | -1.587E-04 |
| 9 | -4.9 | -1.701E-01 | 1.068E-01 | -5.209E-02 | 1.665E-02 | -3.22E-03 | 3.138E-04 | -9.704E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
