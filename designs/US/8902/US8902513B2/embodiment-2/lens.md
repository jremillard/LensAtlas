# Miniature camera lens, 3 elements, 1.435 mm, f/2.41

- lens: US8902513B2/embodiment-2
- source: US8902513B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.435
- f_number: 2.41
- half_field_deg: 35.68
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Ultracompact image pickup lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.435 mm at f/2.41, with a half field of
35.68 degrees.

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
- Half field: 35.68 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1175 | air | stop |
| 2 | 0.44 | 0.25 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 1.002 | 0.25 | air | asphere |
| 4 | -0.535 | 0.18 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -0.572 | 0.02 | air | asphere |
| 6 | 2.137 | 0.25 | 1.5438 / 55.57 | element 3, asphere |
| 7 | 1.202 | 0.06 | air | asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.4 | 1.5168 / 64.2 |  |
| 11 | infinity | 0.038 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.082 | 1.54E+00 | 1.846E+01 | -1.391E+02 | 1.077E+03 | 0 | 0 |
| 3 | 2.009 | 1.331E+00 | -1.325E+01 | 3.885E+02 | -2.456E+03 | 0 | 0 |
| 4 | 2.564 | 3.955E+00 | -1.783E+02 | 4.741E+03 | -6.095E+04 | 3.195E+05 | 0 |
| 5 | -1.204 | -7.731E-01 | -5.933E-01 | -6.216E+01 | 1.307E+03 | -4.9E+03 | 3.1E+01 |
| 6 | 3.211 | -3.294E+00 | 1.085E+01 | -1.761E+01 | 2.563E+01 | -4.094E+01 | 3.26E+01 |
| 7 | 0.02336 | -2.42E+00 | 4.969E+00 | -1.177E+01 | 2.157E+01 | -3.313E+01 | 2.739E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.435 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.68 deg | 1.028 | mm | 0.0206 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
