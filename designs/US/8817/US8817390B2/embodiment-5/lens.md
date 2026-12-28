# Miniature camera lens, 4 elements, 2.146 mm, f/2.44

- lens: US8817390B2/embodiment-5
- source: US8817390B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.146
- f_number: 2.44
- half_field_deg: 36.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.146 mm at f/2.44, with a half field of 36.88 degrees.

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
- Half field: 36.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.0275 | air | stop in the patent, stop |
| 2 | 1.6 | 0.5508 | 1.534622 / 56.1603 | 1 in the patent, element 1, asphere |
| 3 | -1.3657 | 0.2228 | air | 2 in the patent, asphere |
| 4 | -0.7623 | 0.27 | 1.635489 / 23.9114 | 3 in the patent, element 2, asphere |
| 5 | -2.0766 | 0.1294 | air | 4 in the patent, asphere |
| 6 | -3.1254 | 0.5052 | 1.534622 / 56.1603 | 5 in the patent, element 3, asphere |
| 7 | -0.5 | 0.0675 | air | 6 in the patent, asphere |
| 8 | -93 | 0.3 | 1.534622 / 56.1603 | 7 in the patent, element 4, asphere |
| 9 | 0.5806 | 0.28 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.514798 / 54.1983 | 9 in the patent |
| 11 | infinity | 0.385 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.95 | -2.783E-01 | 9.745E-02 | -3.178E+00 | -2.582E+00 | 0 | 0 | 0 |
| 3 | -10.4 | -9.113E-01 | -5.991E-01 | 5.714E+00 | -1.313E+01 | 4.448E+00 | 0 | 0 |
| 4 | 0.2 | 3.014E-01 | -3.798E+00 | 3.832E+01 | -1.103E+02 | 1.21E+02 | 0 | 0 |
| 5 | -5.5 | -1.202E-01 | 1.627E+00 | -1.24E+01 | 4.647E+01 | -8.021E+01 | 5.04E+01 | 0 |
| 6 | 14.2 | -8.86E-02 | 1.798E+00 | -1.046E+01 | 2.359E+01 | -2.476E+01 | 1.219E+01 | -3.28E+00 |
| 7 | -3.83 | -5.646E-01 | 2.368E+00 | -7.006E+00 | 1.201E+01 | -8.972E+00 | -3.039E-01 | 3.857E+00 |
| 8 | 0 | -1.39E-01 | -7.682E-01 | 1.447E+00 | -9.301E-01 | 0 | 0 | 0 |
| 9 | -6.2 | -5.009E-01 | 8.97E-01 | -1.664E+00 | 2.156E+00 | -1.73E+00 | 7.515E-01 | -1.367E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.146 | mm | 0.00858 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.469 | mm | 0.0118 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.045 | mm | 0.0164 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.075 | mm | 0.0086 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.88 deg | 1.61 | mm | 0.0322 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
