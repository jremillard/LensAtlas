# Miniature camera lens, 4 elements, 2.941 mm, f/2

- lens: US8704937B2/example-3
- source: US8704937B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.941
- f_number: 2
- half_field_deg: 39.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Optics, Inc. from the patent "Imaging optical system,
imaging device, and digital apparatus". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.941 mm at f/2, with a half field of 39.05 degrees.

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
- Half field: 39.052 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.055 | air | stop |
| 2 | 3.172 | 0.795 | 1.5447 / 56.15 | element 1, asphere |
| 3 | -2.244 | 0.222 | air | asphere |
| 4 | -2.556 | 0.23 | 1.63469 / 23.87 | element 2, asphere |
| 5 | -89.331 | 0.493 | air | asphere |
| 6 | -1.814 | 0.656 | 1.5447 / 56.15 | element 3, asphere |
| 7 | -1.006 | 0.05 | air | asphere |
| 8 | 1.284 | 0.582 | 1.5447 / 56.15 | element 4, asphere |
| 9 | 0.752 | 1.3 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 6.5752 | -8.7112E-02 | -1.4833E-01 | 1.627E-01 | -2.702E-01 | 0 | 0 |
| 3 | 3.3148 | -1.4703E-01 | 5.602E-02 | 5.9613E-02 | -7.1547E-02 | 0 | 0 |
| 4 | -31.503 | -5.281E-01 | 6.9543E-01 | -2.4006E-01 | -1.6901E-01 | 1.1403E-01 | 0 |
| 5 | -48.877 | -1.4082E-01 | 1.9486E-01 | 2.1007E-02 | -1.4125E-01 | 4.9751E-02 | 0 |
| 6 | -19.352 | -9.4102E-02 | 1.2406E-01 | -2.8863E-01 | 2.9268E-01 | -1.0157E-01 | 0 |
| 7 | -4.1515 | -2.1687E-01 | 2.8104E-01 | -3.187E-01 | 1.8798E-01 | -3.9362E-02 | 0 |
| 8 | -4.86 | -6.3578E-02 | -3.0697E-02 | 4.7119E-02 | -2.8292E-02 | 8.8185E-03 | -1.176E-03 |
| 9 | -3.322 | -9.8387E-02 | 5.3402E-02 | -2.5612E-02 | 7.7164E-03 | -1.2631E-03 | 8.1683E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.941 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.052 deg | 2.434 | mm | 0.0487 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
