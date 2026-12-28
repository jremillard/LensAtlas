# Miniature camera lens, 3 elements, 1.719 mm, f/2.42

- lens: US11573399B2/table-17
- source: US11573399B2
- example: Table 17, TABLE-US-00017 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.719
- f_number: 2.42
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.719 mm at f/2.42, with a half field of
44.7 degrees.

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
- Half field: 44.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.387 | air | stop in the patent, stop |
| 2 | 1.851 | 0.387 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -3.719 | 0.396 | air | 2 in the patent, asphere |
| 4 | -0.816 | 0.235 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -6.52 | 0.114 | air | 4 in the patent, asphere |
| 6 | 0.487 | 0.526 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.972 | 0.822 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.117 | 2.4402E-01 | -3.0854E+00 | 2.2643E+01 | -1.5682E+02 | 6.8645E+02 | -1.6451E+03 | 1.6053E+03 |
| 3 | 59.485 | -8.685E-02 | -2.5844E+00 | 5.4345E+01 | -7.3964E+02 | 6.4922E+03 | -3.1434E+04 | 6.4035E+04 |
| 4 | -19.008 | -4.556E+00 | 5.6844E+01 | -8.8965E+02 | 1.0344E+04 | -7.8283E+04 | 3.8051E+05 | -1.1317E+06 |
| 5 | 27.304 | -8.0612E+00 | 9.1361E+01 | -8.9452E+02 | 6.1966E+03 | -2.8405E+04 | 8.3518E+04 | -1.4767E+05 |
| 6 | -8.8844 | -1.6635E-02 | -3.1504E+00 | 1.2561E+01 | -2.6082E+01 | 3.3444E+01 | -2.7341E+01 | 1.3886E+01 |
| 7 | -0.82602 | -7.0676E-01 | 1.392E-01 | 1.5014E+00 | -3.7869E+00 | 4.7469E+00 | -3.5133E+00 | 1.55E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 1.8575E+06 | -1.2818E+06 |
| 5 | 1.3876E+05 | -5.0848E+04 |
| 6 | -3.9893E+00 | 4.9468E-01 |
| 7 | -3.7873E-01 | 3.9654E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.719 | mm | 0.00688 | printed | TABLE-US-00017 or the text next to it |
| ih | image height of the chief ray, magnitude | 44.7 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
