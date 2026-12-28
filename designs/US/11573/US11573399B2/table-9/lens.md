# Miniature camera lens, 3 elements, 1.825 mm, f/2.42

- lens: US11573399B2/table-9
- source: US11573399B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.825
- f_number: 2.42
- half_field_deg: 43.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.825 mm at f/2.42, with a half field of
43.5 degrees.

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
- Half field: 43.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.408 | air | stop in the patent, stop |
| 2 | 1.648 | 0.421 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -4.014 | 0.379 | air | 2 in the patent, asphere |
| 4 | -0.558 | 0.219 | 1.5444 / 55.82 | 3 in the patent, element 2, asphere |
| 5 | -1.228 | 0.189 | air | 4 in the patent, asphere |
| 6 | 0.422 | 0.368 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.54 | 0.945 | air | 6 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -25.284 | 8.814E-01 | -1.3388E+01 | 1.3413E+02 | -8.4444E+02 | 3.0459E+03 | -5.8814E+03 | 4.7126E+03 |
| 3 | 16.513 | 1.4779E+00 | -7.7263E+01 | 1.6155E+03 | -1.9742E+04 | 1.4055E+05 | -5.4006E+05 | 8.6623E+05 |
| 4 | -1.0829 | -1.0528E+00 | -5.8863E+01 | 1.4904E+03 | -1.8875E+04 | 1.3036E+05 | -4.7758E+05 | 8.5826E+05 |
| 5 | -7.2999 | -9.88E+00 | 1.1397E+02 | -1.1256E+03 | 7.9215E+03 | -3.795E+04 | 1.1655E+05 | -2.001E+05 |
| 6 | -6.2209 | -4.0409E-01 | -1.3323E+00 | 8.0393E+00 | -1.8999E+01 | 2.5984E+01 | -2.1873E+01 | 1.1145E+01 |
| 7 | -4.149 | -7.7526E-01 | 1.6103E+00 | -3.1228E+00 | 4.957E+00 | -5.7506E+00 | 4.4704E+00 | -2.1648E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | -5.7532E+05 | 0 |
| 5 | 1.4323E+05 | 0 |
| 6 | -3.1483E+00 | 3.7809E-01 |
| 7 | 5.8458E-01 | -6.6815E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.825 | mm | 0.0073 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.5 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
