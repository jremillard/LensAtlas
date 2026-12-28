# Miniature camera lens, 4 elements, 3.523 mm, f/2.8

- lens: US8614856B2/embodiment-4
- source: US8614856B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.523
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens for solid-state imaging
element". It has 4 elements and 8 aspheric surfaces. The focal length is 3.523 mm at f/2.8.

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
| 1 | 1.328 | 0.52 | 1.5247 / 56.2 | element 1, stop, asphere |
| 2 | -5.555 | 0.051 | air | asphere |
| 3 | -146.001 | 0.302 | 1.6142 / 25.6 | element 2, asphere |
| 4 | 1.946 | 0.616 | air | asphere |
| 5 | -2.959 | 0.776 | 1.5247 / 56.2 | element 3, asphere |
| 6 | -0.734 | 0.044 | air | asphere |
| 7 | -36.017 | 0.416 | 1.5247 / 56.2 | element 4, asphere |
| 8 | 0.891 | 0.5 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.643 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.01 | -4.768E-02 | 2.3709E-01 | -9.5337E-01 | 1.73425E+00 | -1.46212E+00 | 0 | 0 |
| 2 | -0.022 | 3.2481E-01 | -1.65052E+00 | 6.01768E+00 | -1.44451E+01 | 1.69735E+01 | -7.7566E+00 | 0 |
| 3 | 14559.05 | 4.1207E-01 | -2.20252E+00 | 9.19863E+00 | -2.4517E+01 | 3.41685E+01 | -2.18616E+01 | 4.64846E+00 |
| 4 | -43.793 | 8.5984E-01 | -2.87184E+00 | 8.92026E+00 | -1.75001E+01 | 1.83429E+01 | -7.02542E+00 | -6.9484E-01 |
| 5 | 0.393 | 1.2649E-01 | -9.8175E-01 | 3.44768E+00 | -6.82053E+00 | 8.07182E+00 | -5.24933E+00 | 1.42362E+00 |
| 6 | -4.28 | -2.451E-01 | 1.1938E-01 | 1.5507E-01 | -2.9942E-01 | 3.4187E-01 | -2.0948E-01 | 4.787E-02 |
| 7 | -4923.003 | -2.9701E-01 | 1.5811E-01 | 1.7855E-01 | -3.4994E-01 | 2.5115E-01 | -8.815E-02 | 1.222E-02 |
| 8 | -8.204 | -2.1997E-01 | 1.9119E-01 | -1.2942E-01 | 5.907E-02 | -1.802E-02 | 3.305E-03 | -2.834E-04 |
| 10 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.523 | mm | 0.0141 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number.
