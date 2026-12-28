# Miniature camera lens, 5 elements, 5.269 mm, f/2.8

- lens: USRE45941E/embodiment-3
- source: USRE45941E
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.269
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens for solid-state
image pickup element". It has 5 elements and 10 aspheric surfaces. The focal length is 5.269 mm at
f/2.8.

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
| 1 | 2.093 | 0.608 | 1.5441 / 56 | element 1, stop, asphere |
| 2 | -25.611 | 0.211 | air | asphere |
| 3 | -4.074 | 0.307 | 1.585 / 30 | element 2, asphere |
| 4 | 11.977 | 0.336 | air | asphere |
| 5 | 3.166 | 0.478 | 1.5441 / 56 | element 3, asphere |
| 6 | 4.064 | 0.731 | air | asphere |
| 7 | -2.478 | 0.79 | 1.5247 / 56.26 | element 4, asphere |
| 8 | -1.54 | 0.274 | air | asphere |
| 9 | 3.353 | 0.859 | 1.5247 / 56.26 | element 5, asphere |
| 10 | 1.488 | 0.794 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.713 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.123 | -8.004E-03 | 4.932E-05 | -1.335E-02 | 4.345E-03 | -9.202E-03 | 4.586E-03 | -3.708E-03 |
| 2 | 0 | 1.747E-02 | -2.375E-02 | -1.468E-02 | -1.094E-02 | 3.436E-03 | 0 | 0 |
| 3 | -1.357 | 1.466E-01 | -1.114E-01 | 5.11E-02 | -1.663E-02 | -1.384E-02 | 1.328E-02 | 0 |
| 4 | 0 | 9.639E-02 | -4.03E-02 | 1.113E-02 | 1.39E-02 | -1.439E-02 | 5.879E-03 | 0 |
| 5 | -11.659 | -4.371E-02 | -5.274E-03 | -3.02E-03 | 2.317E-03 | 0 | 0 | 0 |
| 6 | 0.351 | -4.084E-02 | -3.546E-03 | -2.715E-05 | 7.2E-04 | 0 | 0 | 0 |
| 7 | -0.29 | 5.558E-02 | -4.774E-02 | 2.575E-02 | -7.317E-03 | 9.431E-04 | 0 | 0 |
| 8 | -0.648 | 3.087E-02 | -6.449E-03 | -1.021E-03 | 1.386E-03 | -1.344E-04 | 0 | 0 |
| 9 | -12.746 | -7.043E-02 | 1.531E-02 | -2.006E-03 | 4.195E-05 | 2.091E-05 | -1.493E-06 | 8.4E-10 |
| 10 | -4.901 | -4.574E-02 | 1.069E-02 | -2.047E-03 | 2.484E-04 | -1.994E-05 | 1.002E-06 | -2.527E-08 |
| 12 | 0.003436 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.269 | mm | 0.0211 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.584 | mm | 0.0287 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.011 | mm | 0.0481 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
