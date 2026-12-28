# Miniature camera lens, 5 elements, 3.894 mm, f/2.58

- lens: US9494773B2/embodiment-3
- source: US9494773B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.894
- f_number: 2.58
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.894 mm at f/2.58, with a half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.145 | air | stop |
| 2 | 1.644 | 0.559 | 1.5441 / 55.98 | element 1, asphere |
| 3 | -4.408 | 0.025 | air | asphere |
| 4 | -12.995 | 0.3 | 1.5837 / 30.13 | element 2, asphere |
| 5 | 2.092 | 0.476 | air | asphere |
| 6 | -100 | 0.422 | 1.5441 / 55.98 | element 3, asphere |
| 7 | -3.312 | 0.157 | air | asphere |
| 8 | -1.383 | 0.324 | 1.5441 / 55.98 | element 4, asphere |
| 9 | -1.555 | 0.234 | air | asphere |
| 10 | 2.286 | 0.872 | 1.5441 / 55.98 | element 5, asphere |
| 11 | 1.405 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.796 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.829 | 2.742E-02 | 1.508E-02 | -6.244E-02 | -7.095E-02 | -3.371E-02 | 0 | 0 |
| 3 | 18.41 | 9.983E-02 | -2.726E-01 | 2.116E-01 | -1.273E-01 | -8.438E-02 | 0 | 0 |
| 4 | 0 | 3.71E-02 | -2.474E-02 | -1.994E-01 | 1.627E-01 | -2.463E-02 | 0 | 0 |
| 5 | 2.083 | -5.179E-02 | 2.326E-01 | -3.869E-01 | 2.928E-01 | -1.143E-01 | 0 | 0 |
| 6 | 0 | -1.049E-01 | -2.892E-02 | 1.664E-01 | -7.478E-02 | -3.46E-02 | 1.437E-02 | 0 |
| 7 | 0 | -5.744E-02 | -6.743E-02 | 1.115E-01 | -3.441E-02 | 1.717E-03 | 1.073E-03 | 0 |
| 8 | -6.274 | 8.79E-02 | -2.471E-02 | -7.413E-02 | 7.843E-02 | -2.07E-02 | 1.684E-04 | 0 |
| 9 | -7.114 | -6.626E-02 | 1.513E-01 | -1.642E-01 | 8.818E-02 | -1.837E-02 | 5.565E-04 | 0 |
| 10 | 0 | -2.589E-01 | 6.441E-02 | -4.409E-03 | 1.314E-04 | -5.543E-05 | -1.046E-05 | 0 |
| 11 | -2.675 | -1.454E-01 | 6.661E-02 | -2.207E-02 | 4.771E-03 | -5.951E-04 | 3.303E-05 | -1.381E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.894 | mm | 0.0156 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.3 deg | 2.791 | mm | 0.0558 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
