# Miniature camera lens, 4 elements, 5.373 mm, f/3.2

- lens: US8614856B2/embodiment-3
- source: US8614856B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.373
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens for solid-state imaging
element". It has 4 elements and 8 aspheric surfaces. The focal length is 5.373 mm at f/3.2.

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
| 1 | 1.754 | 0.618 | 1.5247 / 56.2 | element 1, stop, asphere |
| 2 | -4.308 | 0.007 | air | asphere |
| 3 | -34.167 | 0.314 | 1.585 / 30 | element 2, asphere |
| 4 | 2.193 | 1.217 | air | asphere |
| 5 | -1.454 | 0.586 | 1.5441 / 56 | element 3, asphere |
| 6 | -0.82 | 0.041 | air | asphere |
| 7 | -84.39 | 0.508 | 1.5247 / 56.2 | element 4, asphere |
| 8 | 1.462 | 0.5 | air | asphere |
| 9 | infinity | 0.25 | 1.5168 / 64.2 |  |
| 10 | infinity | 1.824 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.019 | -2.624E-02 | -1.991E-02 | -5.342E-02 | 4.102E-02 | -6.604E-02 | 0 | 0 |
| 2 | 0.284 | 2.232E-02 | -7.083E-02 | -8.579E-02 | 1.2518E-01 | -6.833E-02 | 0 | 0 |
| 3 | 650.474 | 5.47E-02 | -9.925E-03 | -6.939E-02 | 1.1556E-01 | -3.433E-02 | 0 | 0 |
| 4 | -0.084 | 3.682E-02 | 4.946E-02 | -3.139E-03 | -8.425E-03 | 4.379E-03 | 0 | 0 |
| 5 | -0.014 | 1.472E-03 | -8.03E-02 | 1.5297E-01 | -9.551E-03 | -1.929E-02 | 0 | 0 |
| 6 | -3.466 | -2.1429E-01 | 1.3081E-01 | -7.358E-02 | 5.15E-02 | -9.681E-04 | -5.151E-03 | 0 |
| 7 | 2760.668 | -7.052E-02 | -8.678E-03 | 4.689E-02 | -3.486E-02 | 1.055E-02 | -1.137E-03 | 0 |
| 8 | -14.674 | -1.1115E-01 | 5.72E-02 | -2.901E-02 | 1.081E-02 | -2.899E-03 | 4.637E-04 | -3.328E-05 |
| 10 | 0.0547 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.373 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
