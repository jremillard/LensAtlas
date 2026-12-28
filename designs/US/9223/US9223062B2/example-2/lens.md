# Miniature camera lens, 4 elements, 2.89 mm, f/2.25

- lens: US9223062B2/example-2
- source: US9223062B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.25
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.89 mm at f/2.25, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.343 | 0.5 | 1.5438 / 55.57 | 1 in the patent, element 1, asphere |
| 3 | -5.487 | 0.03 | air | 2 in the patent, asphere |
| 4 | -16.761 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 2.528 | 0.555 | air | 4 in the patent, asphere |
| 6 | -3.76 | 0.609 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.821 | 0.052 | air | 6 in the patent, asphere |
| 8 | 4.558 | 0.422 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.739 | 0.25 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.626 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1887 | -4.009E-02 | 3.393E-02 | -7.032E-01 | 1.333E+00 | -1.114E+00 | 0 | 0 |
| 3 | 0 | 2.856E-01 | -2.074E+00 | 6.083E+00 | -8.079E+00 | 4.072E+00 | 0 | 0 |
| 4 | 0 | 3.807E-01 | -2.068E+00 | 5.98E+00 | -6.837E+00 | 2.927E+00 | 0 | 0 |
| 5 | -1.658 | 2.424E-01 | -5.114E-01 | 9.155E-01 | 4.578E-02 | -4.114E-01 | 0 | 0 |
| 6 | 7.078 | 1.307E-01 | -1.682E-01 | 3.462E-01 | -1.256E+00 | 1.885E+00 | -1.225E+00 | 1.71E-01 |
| 7 | -4.724 | -7.304E-02 | 5.321E-02 | 1.126E-02 | -1.971E-02 | -5.94E-02 | 6.911E-02 | -1.987E-02 |
| 8 | 0 | -3.067E-01 | 1.163E-01 | 7.651E-03 | -6.27E-03 | -2.89E-03 | 1.432E-03 | -1.573E-04 |
| 9 | -5.573 | -1.933E-01 | 1.19E-01 | -5.932E-02 | 1.89E-02 | -3.379E-03 | 2.234E-04 | 7.61E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
