# Miniature camera lens, 6 elements, 3.408 mm, f/2.26

- lens: US9804364B2/example-13
- source: US9804364B2
- example: Example 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.408
- f_number: 2.26
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 6 elements
and 12 aspheric surfaces. The focal length is 3.408 mm at f/2.26, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.886 | 0.35 | 1.5348 / 55.66 | element 1, asphere |
| 2 | -2.233 | 0.025 | air | asphere |
| 3 | infinity | 0.06 | air | stop |
| 4 | 2.096 | 0.747 | 1.5348 / 55.66 | element 2, asphere |
| 5 | -4.044 | 0.173 | air | asphere |
| 6 | -2.032 | 0.22 | 1.6349 / 23.97 | element 3, asphere |
| 7 | -7.701 | 0.268 | air | asphere |
| 8 | -25.63 | 0.574 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -4.045 | 0.246 | air | asphere |
| 10 | -1.885 | 0.591 | 1.6142 / 25.58 | element 5, asphere |
| 11 | -1.421 | 0.047 | air | asphere |
| 12 | 4.133 | 0.759 | 1.5348 / 55.66 | element 6, asphere |
| 13 | 1.088 | 0.32 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.413 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -7.311E-02 | 5.388E-02 | -4.853E-02 | 3.39E-02 | 3.805E-04 | -4.346E-03 | 0 |
| 2 | 0 | -1.49E-02 | -2.334E-03 | 2.356E-02 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.401E-02 | -2.387E-02 | -7.272E-02 | 0 | 0 | 0 | 0 |
| 5 | -15.95 | -2.358E-01 | -5.719E-02 | 2.254E-01 | -1.333E-01 | 2.467E-02 | -1.423E-02 | 0 |
| 6 | 0.7858 | -2.803E-01 | 3.673E-01 | 1.186E-01 | -1.808E-01 | 3.472E-02 | 6.108E-03 | 0 |
| 7 | 0 | -1.51E-01 | 2.863E-01 | 1.806E-02 | -2.054E-01 | 1.547E-01 | -3.45E-02 | 0 |
| 8 | 0 | -9.634E-02 | -1.04E-01 | 1.942E-01 | -1.583E-01 | 4.658E-02 | 1.299E-02 | 0 |
| 9 | 8.928 | -1.032E-01 | 3.758E-02 | 2.211E-04 | 3.015E-03 | -5.074E-03 | 4.069E-03 | 0 |
| 10 | 1.189 | 6.2E-02 | -2.942E-02 | 3.234E-02 | -7.435E-03 | -9.914E-03 | 6.517E-03 | 0 |
| 11 | -0.4716 | 1.931E-01 | -1.579E-01 | 1.07E-01 | -5.399E-02 | 1.521E-02 | -1.382E-03 | 0 |
| 12 | 4.1 | -1.732E-01 | 2.814E-02 | -2.561E-02 | 1.107E-02 | -3.305E-03 | 5.822E-04 | 4.3E-05 |
| 13 | -5.295 | -6.714E-02 | 2.874E-02 | -1.137E-02 | 3.021E-03 | -5.263E-04 | 5.301E-05 | -2.313E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.408 | mm | 0.0136 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.0 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
