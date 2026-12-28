# Miniature camera lens, 3 elements, 1.41 mm, f/2.6

- lens: US8724239B2/embodiment-2
- source: US8724239B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.41
- f_number: 2.6
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical lens system for image
taking". It has 3 elements and 6 aspheric surfaces. The focal length is 1.41 mm at f/2.6, with a
half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.9013 | 0.24 | 1.64 / 23.3 | element 1, asphere |
| 2 | 18.8253 | 0.132 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 50 | 0.767 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.49659 | 0.05 | air | asphere |
| 6 | 1.18135 | 0.24 | 1.634 / 23.8 | element 3, asphere |
| 7 | 0.53711 | 0.5 | air | asphere |
| 8 | infinity | 0.3 | 1.517 / 64.2 |  |
| 9 | infinity | 0.424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.25306E+00 | -1.21239E+00 | 2.25266E+00 | -1.10175E+01 | -2.61077E+01 | 8.66176E+01 | 0 |
| 2 | 0 | 3.25457E+00 | -5.08862E+00 | 1.03263E+02 | -4.29061E+02 | -2.0871E+00 | 0 | 0 |
| 4 | -1 | 1.24472E+00 | 1.39356E-01 | -5.10381E+01 | 1.36217E+02 | -2.03115E+00 | 0 | 0 |
| 5 | -0.853862 | 1.55132E-01 | -2.36185E-01 | -7.15161E+00 | 1.44659E+01 | -1.66525E+01 | -1.62052E+01 | 0 |
| 6 | -17.1915 | -1.02866E+00 | -6.20494E-01 | -4.58334E-01 | 4.37274E+00 | -7.18595E+01 | -1.0268E+01 | 1.62863E+02 |
| 7 | -1.08846 | -3.31979E+00 | 1.07762E+01 | -3.16773E+01 | 5.69854E+01 | -5.18324E+01 | 1.12257E+01 | 9.15757E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.41 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.41 | mm | 0.0753 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.91 | mm | 0.00728 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.82 | mm | 0.0146 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
