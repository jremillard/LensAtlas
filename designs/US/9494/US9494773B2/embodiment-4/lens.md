# Miniature camera lens, 5 elements, 3.83 mm, f/2.34

- lens: US9494773B2/embodiment-4
- source: US9494773B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.83
- f_number: 2.34
- half_field_deg: 35.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.83 mm at f/2.34, with a half field of 35.58 degrees.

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
- Half field: 35.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.643 | 0.559 | 1.5441 / 55.98 | element 1, asphere |
| 3 | -10.528 | 0.025 | air | asphere |
| 4 | 6.987 | 0.3 | 1.6355 / 23.91 | element 2, asphere |
| 5 | 2.022 | 0.476 | air | asphere |
| 6 | -9.746 | 0.422 | 1.5441 / 55.98 | element 3, asphere |
| 7 | -2.99 | 0.157 | air | asphere |
| 8 | -1.273 | 0.324 | 1.5441 / 55.98 | element 4, asphere |
| 9 | -1.434 | 0.234 | air | asphere |
| 10 | 2.417 | 0.89 | 1.5441 / 55.98 | element 5, asphere |
| 11 | 1.493 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.708 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.761 | 2.686E-02 | 2.299E-02 | -7.311E-02 | -8.653E-02 | 7.55E-02 | 0 | 0 |
| 3 | 99 | 6.502E-02 | -2.721E-01 | 2.035E-01 | -1.121E-01 | 8.868E-02 | 0 | 0 |
| 4 | 0 | 3.011E-02 | -4.555E-02 | -1.602E-01 | 2.693E-01 | -1.523E-02 | 0 | 0 |
| 5 | 2.006 | -4.847E-02 | 2.204E-01 | -4.034E-01 | 3.051E-01 | -3.165E-02 | 0 | 0 |
| 6 | -8.958 | -1.317E-01 | -2.418E-02 | 1.716E-01 | -8.039E-02 | -4.69E-02 | 2.336E-02 | 0 |
| 7 | 0 | -6.512E-02 | -6.219E-02 | 1.107E-01 | -3.653E-02 | 1.414E-03 | 2.051E-03 | 0 |
| 8 | -5.397 | 8.454E-02 | -2.477E-02 | -7.272E-02 | 7.916E-02 | -2.062E-02 | -2.242E-05 | 0 |
| 9 | -6.045 | -7.363E-02 | 1.556E-01 | -1.627E-01 | 8.814E-02 | -1.84E-02 | 5.937E-04 | 0 |
| 10 | 0 | -2.501E-01 | 6.296E-02 | -4.865E-03 | 8.702E-05 | -4.462E-05 | -2.153E-07 | 0 |
| 11 | -2.659 | -1.452E-01 | 6.529E-02 | -2.205E-02 | 4.782E-03 | -5.934E-04 | 3.308E-05 | -2.681E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.83 | mm | 0.0153 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.58 deg | 2.791 | mm | 0.0558 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
