# Miniature camera lens, 6 elements, 7.505 mm, f/1.88

- lens: US9411130B2/embodiment-4
- source: US9411130B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.505
- f_number: 1.88
- half_field_deg: 33.29
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens and
electronic apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 7.505 mm at
f/1.88, with a half field of 33.29 degrees.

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
- Half field: 33.29 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.384 | 1.24 | 1.53113 / 55.75 | element 1, asphere |
| 2 | -119.424 | 0.1 | air | asphere |
| 3 | infinity | 0.445 | air | stop |
| 4 | 11.987 | 0.58 | 1.65055 / 21.53 | element 2, asphere |
| 5 | 3.329 | 0.454 | air | asphere |
| 6 | 9.222 | 0.7 | 1.53113 / 55.75 | element 3, asphere |
| 7 | 11.043 | 0.15 | air | asphere |
| 8 | 6.012 | 0.71 | 1.65055 / 21.53 | element 4, asphere |
| 9 | 11.93 | 0.746 | air | asphere |
| 10 | -73.806 | 1.32 | 1.53113 / 55.75 | element 5, asphere |
| 11 | -1.814 | 0.288 | air | asphere |
| 12 | -11.137 | 0.58 | 1.53113 / 55.75 | element 6, asphere |
| 13 | 1.839 | 0.655 | air | asphere |
| 14 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 3.669E-04 | 1.214E-04 | 1.628E-05 | 2.005E-06 | 0 |
| 2 | 0 | 1.094E-03 | 6.403E-04 | -1.393E-04 | 7.63E-06 | 0 |
| 4 | 0 | -1.808E-02 | 4.971E-03 | -1.126E-03 | 8.737E-05 | 0 |
| 5 | 0 | -2.384E-02 | 5.998E-03 | -1.311E-03 | 9.737E-05 | 0 |
| 6 | 0 | -4.809E-03 | -7.481E-04 | 1.351E-04 | -5.6E-07 | 0 |
| 7 | 0 | -2.084E-02 | 1.72E-03 | 4.019E-05 | 3.612E-05 | 0 |
| 8 | 0 | -2.404E-02 | 1.316E-03 | 5.198E-04 | -6.055E-05 | 0 |
| 9 | 0 | -1.36E-02 | 8.331E-04 | 1.639E-04 | -1.908E-05 | 0 |
| 10 | 0 | -1.138E-02 | 1.871E-03 | -1.843E-04 | 2.483E-06 | 0 |
| 11 | -5.55 | -1.235E-02 | 3.108E-03 | -2.178E-04 | 3.846E-06 | 0 |
| 12 | 1.247 | -1.234E-02 | 1.988E-03 | -1.019E-04 | 1.752E-06 | 0 |
| 13 | -7.849 | -1.135E-02 | 1.128E-03 | -8.308E-05 | 2.996E-06 | -4.39E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.505 | mm | 0.03 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 33.29 deg | 4.9 | mm | 0.098 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
