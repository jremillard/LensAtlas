# Miniature camera lens, 4 elements, 2.46 mm, f/2.88

- lens: US8111471B2/table-8
- source: US8111471B2
- example: Table 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Imaging lens, imaging device,
and portable terminal". It has 4 elements and 6 aspheric surfaces. The focal length is 2.46 mm at
f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.946 | 0.201 | 1.514 / 58.1 | element 1, asphere |
| 2 | infinity | 0.3 | 1.6492 / 29.9 | stop |
| 3 | infinity | 0.05 | 1.514 / 58.1 | element 2 |
| 4 | 2.286 | 0.459 | air | asphere |
| 5 | -2.341 | 0.89 | 1.5264 / 53.8 | element 3, asphere |
| 6 | -0.995 | 0.2 | air | asphere |
| 7 | 1.718 | 0.4 | 1.632 / 23.4 | element 4, asphere |
| 8 | 0.696 | 0.315 | air | asphere |
| 9 | infinity | 0.2 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.199962 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.93086 | -4.4171E-02 | -3.272E-01 | 6.6567E-01 | -1.4742E+00 | 0 | 0 |
| 4 | 9.0114 | 1.4931E-01 | 3.9723E-01 | -9.4261E-01 | 6.4118E+00 | 0 | 0 |
| 5 | -8.0161 | -2.6422E-01 | -9.1341E-01 | -3.7717E-01 | 1.0403E+01 | -3.2261E+01 | 3.8107E+01 |
| 6 | -0.38908 | -3.6779E-01 | 7.4698E-01 | -8.83E-01 | 2.6488E-02 | 6.9897E-01 | -2.2672E-01 |
| 7 | -30 | -8.4056E-01 | 5.5177E-01 | -1.7421E-02 | -8.2653E-02 | 1.7336E-02 | 0 |
| 8 | -5.4862 | -2.97E-01 | 1.7929E-01 | -8.5911E-02 | 2.6154E-02 | -3.4755E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.2 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 1.75 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height, aspheric terms, stop.
