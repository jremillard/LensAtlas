# Miniature camera lens, 4 elements, 4.715 mm, f/2.8

- lens: US8614856B2/embodiment-2
- source: US8614856B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.715
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens for solid-state imaging
element". It has 4 elements and 8 aspheric surfaces. The focal length is 4.715 mm at f/2.8.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.751 | 0.638 | 1.5247 / 56.2 | element 1, stop, asphere |
| 2 | -4.343 | 0.028 | air | asphere |
| 3 | -69.176 | 0.348 | 1.585 / 30 | element 2, asphere |
| 4 | 2.296 | 0.946 | air | asphere |
| 5 | -1.489 | 0.623 | 1.5247 / 56.2 | element 3, asphere |
| 6 | -0.809 | 0.054 | air | asphere |
| 7 | -111.906 | 0.539 | 1.5247 / 56.2 | element 4, asphere |
| 8 | 1.424 | 0.8 | air | asphere |
| 9 | infinity | 0.25 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.098 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0007672 | -2.658E-02 | -2.132E-02 | -5.304E-02 | 4.325E-02 | -6.171E-02 | 0 | 0 |
| 2 | 0.113 | 2.264E-02 | -7.042E-02 | -8.543E-02 | 1.2558E-01 | -6.711E-02 | 0 | 0 |
| 3 | 78.473 | 5.51E-02 | -9.749E-03 | -6.911E-02 | 1.1494E-01 | -3.661E-02 | 0 | 0 |
| 4 | 0.082 | 3.84E-02 | 4.7E-02 | -5.85E-03 | -7.282E-03 | 1.207E-02 | 0 | 0 |
| 5 | 0.071 | -1.965E-04 | -8.065E-02 | 1.536E-01 | -8.792E-03 | -1.893E-02 | 0 | 0 |
| 6 | -3.376 | -2.102E-01 | 1.3252E-01 | -7.306E-02 | 5.169E-02 | -8.685E-04 | -5.104E-03 | 0 |
| 7 | 462.062 | -6.881E-02 | -8.981E-03 | 4.674E-02 | -3.489E-02 | 1.055E-02 | -1.13E-03 | 0 |
| 8 | -13.394 | -1.0986E-01 | 5.672E-02 | -2.901E-02 | 1.082E-02 | -2.898E-03 | 4.636E-04 | -3.347E-05 |
| 10 | 0.0551 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.715 | mm | 0.0189 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
