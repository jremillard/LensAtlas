# Miniature camera lens, 3 elements, 3.68 mm, f/2.88

- lens: US8558939B2/example-8
- source: US8558939B2
- example: Example 8, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.68
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens
and image pickup apparatus". It has 3 elements and 6 aspheric surfaces. The focal length is 3.68 mm
at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 2 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.05 | air |  |
| 2 | infinity | -0.23 | air | stop |
| 3 | 1.06 | 0.8 | 1.5691 / 71.3 | element 1, asphere |
| 4 | 1.809 | 0.53 | air | asphere |
| 5 | -150.54 | 0.3 | 1.8136 / 25.7 | element 2, asphere |
| 6 | 9.457 | 0.43 | air | asphere |
| 7 | 3.094 | 0.7 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 2.246 | 0.19 | air | asphere |
| 9 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.21132 | 2.5157E-02 | 5.7169E-02 | -5.3583E-02 | 1.7446E-01 | -4.9898E-02 | -6.4533E-02 | 0 |
| 4 | 5.3495 | 4.1313E-02 | -1.5012E-01 | 5.8596E-01 | 6.9349E-02 | -3.2662E+00 | 6.2554E+00 | 0 |
| 5 | 0.54383 | -1.5035E-01 | 8.7564E-02 | -3.0077E-01 | 6.3234E-02 | -8.4388E-01 | 2.2945E+00 | -1.9267E+00 |
| 6 | -44.723 | -1.1815E-01 | 9.7851E-02 | -6.4397E-02 | -3.4183E-02 | -5.6317E-04 | 9.1134E-02 | -5.3866E-02 |
| 7 | -11.656 | -1.6913E-01 | 4.1204E-02 | 1.6015E-03 | 2.3538E-03 | -3.4018E-04 | -5.5183E-04 | 9.6269E-05 |
| 8 | -6.3476 | -1.1136E-01 | 2.3821E-02 | -1.1363E-02 | 2.2894E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.19 | mm | 0.006 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
- **Doubtful value** `bf` (calculated 0.196132): fB printed to two decimals as a design value;
  paraxial focus of the printed table is 0.1961.
