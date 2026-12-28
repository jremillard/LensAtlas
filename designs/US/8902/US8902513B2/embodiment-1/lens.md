# Miniature camera lens, 3 elements, 1.431 mm, f/2.43

- lens: US8902513B2/embodiment-1
- source: US8902513B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.431
- f_number: 2.43
- half_field_deg: 35.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Ultracompact image pickup lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.431 mm at f/2.43, with a half field of
35.74 degrees.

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
- Half field: 35.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1175 | air | stop |
| 2 | 0.44 | 0.25 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 1.002 | 0.25 | air | asphere |
| 4 | -0.535 | 0.18 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -0.572 | 0.02 | air | asphere |
| 6 | 2.233 | 0.25 | 1.5438 / 55.57 | element 3, asphere |
| 7 | 1.257 | 0.06 | air | asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.037 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.082 | 1.54E+00 | 1.846E+01 | -1.391E+02 | 1.077E+03 | 0 | 0 |
| 3 | 2.009 | 1.331E+00 | -1.325E+01 | 3.885E+02 | -2.456E+03 | 0 | 0 |
| 4 | 2.564 | 3.955E+00 | -1.783E+02 | 4.741E+03 | -6.095E+04 | 3.195E+05 | 0 |
| 5 | -1.204 | -7.731E-01 | -5.933E-01 | -6.216E+01 | 1.307E+03 | -4.9E+03 | 3.1E+01 |
| 6 | 3.045 | -3.304E+00 | 1.175E+01 | -2.103E+01 | 2.777E+01 | -3.234E+01 | 2.084E+01 |
| 7 | -3.849 | -2.202E+00 | 5.552E+00 | -1.297E+01 | 1.872E+01 | -2.197E+01 | 1.776E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.431 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.74 deg | 1.028 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
