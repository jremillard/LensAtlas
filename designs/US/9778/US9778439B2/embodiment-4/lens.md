# Miniature camera lens, 3 elements, 1.944 mm, f/2.2

- lens: US9778439B2/embodiment-4
- source: US9778439B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.944
- f_number: 2.2
- half_field_deg: 42.96
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.944 mm at
f/2.2, with a half field of 42.96 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 2399.6 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.963 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.02172 | air | stop |
| 2 | 1.411 | 0.6456 | 1.544 / 56.09 | element 1, asphere |
| 3 | -1.64978 | 0.26887 | air | asphere |
| 4 | -0.36295 | 0.19067 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.54441 | 0.02 | air | asphere |
| 6 | 1.37712 | 0.79205 | 1.544 / 56.09 | element 3, asphere |
| 7 | 1.93843 | 0.10424 | air | asphere |
| 8 | infinity | 0.17597 | 1.517 / 64.13 |  |
| 9 | infinity | 0.54389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.1110676 | -2.764018E-01 | 1.655587E+00 | -2.881177E+01 | 1.772338E+02 | -2.727327E+02 | -3.097501E+03 | 1.85978E+04 |
| 3 | -49.13818 | -2.098059E+00 | 1.216481E+01 | -1.004569E+02 | 5.751315E+02 | -1.861729E+03 | 3.084805E+03 | -2.061909E+03 |
| 4 | -3.233806 | -3.59249E+00 | 2.454375E+01 | -4.383268E+01 | -9.158487E+01 | 7.369234E+02 | -2.249369E+03 | 3.934874E+03 |
| 5 | -2.778199 | -1.730798E+00 | 1.653273E+01 | -7.238981E+01 | 3.081984E+02 | -9.169796E+02 | 1.555735E+03 | -1.352941E+03 |
| 6 | -59.22462 | -2.101008E-01 | 1.472199E+00 | -1.414633E+01 | 6.738621E+01 | -1.960705E+02 | 3.506094E+02 | -3.640651E+02 |
| 7 | -5.226612 | -3.899924E-01 | 7.525561E-01 | -1.273214E+00 | 1.386173E+00 | -9.53105E-01 | 3.83007E-01 | -8.048162E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.703737E+04 | 1.898894E+04 |
| 3 | 1.261382E+01 | -1.074422E+01 |
| 4 | -3.517272E+03 | 1.076593E+03 |
| 5 | 5.279047E+02 | -1.136961E+02 |
| 6 | 1.887264E+02 | -3.16423E+01 |
| 7 | 8.211851E-03 | -9.796242E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.944 | mm | 0.00778 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.505 | mm | 0.012 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.864 | mm | 0.0229 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.815 | mm | 0.0465 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.963 deg | 1.814 | mm | 0.0363 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
