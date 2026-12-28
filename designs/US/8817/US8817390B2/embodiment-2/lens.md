# Miniature camera lens, 4 elements, 2.113 mm, f/2.41

- lens: US8817390B2/embodiment-2
- source: US8817390B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.113
- f_number: 2.41
- half_field_deg: 37.31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.113 mm at f/2.41, with a half field of 37.31 degrees.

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
- Half field: 37.31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop in the patent, stop |
| 2 | 1.53 | 0.583 | 1.534622 / 56.1603 | 1 in the patent, element 1, asphere |
| 3 | -1.4053 | 0.269 | air | 2 in the patent, asphere |
| 4 | -0.5542 | 0.27 | 1.635489 / 23.9114 | 3 in the patent, element 2, asphere |
| 5 | -1.1767 | 0.0483 | air | 4 in the patent, asphere |
| 6 | -6.3097 | 0.5193 | 1.534622 / 56.1603 | 5 in the patent, element 3, asphere |
| 7 | -0.4766 | 0.02 | air | 6 in the patent, asphere |
| 8 | -99.0084 | 0.3 | 1.534622 / 56.1603 | 7 in the patent, element 4, asphere |
| 9 | 0.524492 | 0.28 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.514798 / 54.1983 | 9 in the patent |
| 11 | infinity | 0.4272 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.26E-01 | -8.538E-01 | 2.592E+00 | -1.406E+01 | 0 | 0 | 0 |
| 3 | -21.8 | -1.305E+00 | 1.51E+00 | -1.029E+00 | -3.746E+00 | 1.447E+00 | 0 | 0 |
| 4 | -0.34 | 7.278E-01 | -2.477E+00 | 3.497E+01 | -1.082E+02 | 1.227E+02 | 0 | 0 |
| 5 | -2.2 | 3.08E-02 | 2.405E+00 | -1.258E+01 | 4.436E+01 | -7.945E+01 | 5.302E+01 | 0 |
| 6 | 0 | -1.316E-01 | 2.076E+00 | -1.012E+01 | 2.337E+01 | -2.433E+01 | 7.624E+00 | 0 |
| 7 | -4.58 | -5.276E-01 | 2.673E+00 | -7.614E+00 | 1.217E+01 | -7.864E+00 | 3.477E-01 | 9.708E-01 |
| 8 | 0 | -9.07E-02 | -6.649E-01 | 1.076E+00 | -6.227E-01 | 1.214E-01 | 0 | 0 |
| 9 | -6.9 | -4.632E-01 | 9.046E-01 | -1.792E+00 | 2.298E+00 | -1.758E+00 | 7.23E-01 | -1.242E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.113 | mm | 0.00845 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.467 | mm | 0.0117 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -1.97 | mm | 0.0158 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.932 | mm | 0.00746 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.972 | mm | 0.00778 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.31 deg | 1.61 | mm | 0.0322 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
