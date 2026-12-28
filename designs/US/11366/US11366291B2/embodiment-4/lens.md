# Miniature camera lens, 3 elements, 2.125 mm, f/2.44

- lens: US11366291B2/embodiment-4
- source: US11366291B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.125
- f_number: 2.44
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 2.125 mm at f/2.44, with a half field
of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.009 | air | stop in the patent, stop |
| 2 | 1.096 | 0.622 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -2.094 | 0.248 | air | 2 in the patent, asphere |
| 4 | -0.636 | 0.283 | 1.6859 / 31.06 | 3 in the patent, element 2, asphere |
| 5 | -2.502 | 0.223 | air | 4 in the patent, asphere |
| 6 | 0.831 | 0.812 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 1.374 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.159 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.23019 | -1.9026E-01 | 6.9812E-01 | -4.3673E+01 | 8.4303E+02 | -1.0024E+04 | 7.2745E+04 | -3.1772E+05 |
| 3 | 7.9269 | -7.5905E-01 | -2.8194E+00 | 5.7298E+01 | -7.0285E+02 | 5.3669E+03 | -2.5485E+04 | 7.3251E+04 |
| 4 | 0.11935 | -2.3124E+00 | 2.8194E+01 | -3.1053E+02 | 3.0888E+03 | -1.8513E+04 | 6.4927E+04 | -1.2733E+05 |
| 5 | 3.7735 | -3.0086E+00 | 2.3921E+01 | -1.5145E+02 | 8.1572E+02 | -3.0021E+03 | 7.4243E+03 | -1.2231E+04 |
| 6 | -9.5221 | -5.1544E-01 | 6.5558E-01 | -4.7479E-01 | 1.2654E+00 | -3.6099E+00 | 5.0579E+00 | -3.7006E+00 |
| 7 | -0.53171 | -3.6992E-01 | 1.1548E-01 | 8.6571E-02 | -8.6016E-02 | -2.6646E-03 | 3.3551E-02 | -1.8284E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 7.6567E+05 | -7.8759E+05 |
| 3 | -1.1716E+05 | 8.0038E+04 |
| 4 | 1.1898E+05 | -2.7812E+04 |
| 5 | 1.2341E+04 | -5.7708E+03 |
| 6 | 1.3822E+00 | -2.0927E-01 |
| 7 | 4.2734E-03 | -3.8892E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.125 | mm | 0.0085 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.0 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
