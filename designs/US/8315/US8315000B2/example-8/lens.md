# Optical disc lens or collimator, 4 elements, 5 mm, f/3.2

- lens: US8315000B2/example-8
- source: US8315000B2
- example: Example 8, in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 3.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An optical disc lens or collimator by Konica Minolta Opto, Inc. from the patent "Image pickup lens,
image pickup apparatus and mobile terminal". It has 4 elements and 8 aspheric surfaces. The focal
length is 5 mm at f/3.2.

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
| 1 | infinity | 0.15 | air | stop |
| 2 | 38.1 | 1.09 | 1.497 / 81 | element 1, asphere |
| 3 | -2.325 | 0.2 | air | asphere |
| 4 | 3.045 | 0.52 | 1.84666 / 23.8 | element 2, asphere |
| 5 | 1.931 | 0.83 | air | asphere |
| 6 | -7.991 | 1.94 | 1.492 / 58 | element 3, asphere |
| 7 | -1.477 | 0.29 | air | asphere |
| 8 | 6.908 | 0.9 | 1.571 / 34 | element 4, asphere |
| 9 | 1.433 | 1 | air | asphere |
| 10 | infinity | 0.1 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -20 | -2.87906E-02 | -1.0042E-02 | 6.12642E-03 | -3.85125E-03 | 0 |
| 3 | 0.763658 | 3.65208E-03 | 5.30203E-03 | -3.9855E-04 | -4.29778E-04 | 0 |
| 4 | -1.32336 | -2.73738E-02 | 1.34013E-02 | -2.1029E-03 | -1.0318E-05 | 0 |
| 5 | -2.73406 | -9.17435E-03 | 7.20463E-03 | 2.25528E-04 | -3.8211E-04 | 0 |
| 6 | 13.4801 | 1.82975E-02 | -3.73206E-03 | 2.50792E-03 | -2.48875E-04 | 0 |
| 7 | -3.22893 | -2.46558E-02 | 4.92926E-03 | -4.04466E-04 | 2.4646E-05 | 1.0504E-05 |
| 8 | 3.26782 | -4.93107E-02 | 8.12659E-03 | -9.39729E-04 | 5.452E-05 | -1.201E-06 |
| 9 | -4.73984 | -2.65931E-02 | 4.60075E-03 | -5.7451E-04 | 3.7136E-05 | -9.96E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
