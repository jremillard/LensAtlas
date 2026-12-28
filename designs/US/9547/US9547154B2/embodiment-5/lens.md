# Miniature camera lens, 4 elements, 2.344 mm, f/2.05

- lens: US9547154B2/embodiment-5
- source: US9547154B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.344
- f_number: 2.05
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.344 mm at
f/2.05, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.05 | air | stop |
| 2 | 1.791162158 | 0.525 | 1.544 / 56.09 | element 1, asphere |
| 3 | -27.29469639 | 0.001 | air | asphere |
| 4 | infinity | 0.24 | air |  |
| 5 | 192.2396163 | 0.216 | 1.642 / 22.46 | element 2, asphere |
| 6 | 6.953278033 | 0.193 | air | asphere |
| 7 | -0.913380109 | 0.451 | 1.546 / 54.48 | element 3, asphere |
| 8 | -0.681500067 | 0.025 | air | asphere |
| 9 | 1.369493694 | 0.522 | 1.544 / 56.09 | element 4, asphere |
| 10 | 0.867955184 | 0.278 | air | asphere |
| 11 | infinity | 0.2 | 1.517 / 64.13 |  |
| 12 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.41502 | 4.70029E-01 | -2.683426E+00 | 1.389267E+01 | -5.256507E+01 | 1.075951E+02 | -9.322212E+01 | 0 |
| 3 | -0.000002687513 | -3.732708E-01 | -1.998799E-01 | 4.282276E-01 | -4.690586E+00 | 1.398585E+01 | -1.408746E+01 | 0 |
| 5 | -0.03678229 | -9.826101E-01 | 3.226924E+00 | -2.577515E+01 | 7.47824E+01 | -8.865238E+01 | 3.660682E+01 | 0 |
| 6 | -90 | -3.445585E-01 | 1.102678E+00 | -3.424785E+00 | 3.549108E+00 | -2.747822E-01 | -9.260552E-01 | 0 |
| 7 | -0.1332714 | 7.235676E-01 | -1.43886E+00 | 1.360767E+01 | -4.606272E+01 | 7.360258E+01 | -5.702299E+01 | 1.753693E+01 |
| 8 | -3.65862 | -8.232659E-01 | 1.198598E+00 | 2.281161E+00 | -1.926093E+01 | 5.804735E+01 | -9.340076E+01 | 8.549761E+01 |
| 9 | -0.1314189 | -4.761457E-01 | 3.201405E-01 | -2.647136E-01 | 1.281055E-01 | -3.56612E-03 | -2.900744E-02 | 5.858937E-03 |
| 10 | -4.161514 | -2.784669E-01 | 3.95055E-01 | -5.603426E-01 | 5.891637E-01 | -4.285164E-01 | 2.060858E-01 | -6.204344E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -4.209504E+01 | 8.614764E+00 |
| 9 | 5.235025E-03 | -1.882416E-03 |
| 10 | 1.053173E-02 | -7.669237E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3442 | mm | 0.00938 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.099 | mm | 0.0248 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.145 | mm | 0.0892 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.904 | mm | 0.0232 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.864 | mm | 0.0549 | printed | TABLE-US-00015 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element2` (calculated -11.2422): the patent's element focal lengths are
  computed at its 555 nm reference wavelength, while the listed indices/Abbe numbers look like
  d-line values; the high-dispersion 1.642 element differs by about 0.9%.
