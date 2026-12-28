# Miniature camera lens, 3 elements, 3.68 mm, f/2.88

- lens: US8558939B2/example-5
- source: US8558939B2
- example: Example 5, TABLE-US-00005 in text.md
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
| 3 | 1.103 | 0.78 | 1.5691 / 71.3 | element 1, asphere |
| 4 | 1.907 | 0.52 | air | asphere |
| 5 | -20.461 | 0.35 | 1.8136 / 25.7 | element 2, asphere |
| 6 | -46.751 | 0.54 | air | asphere |
| 7 | 4.723 | 0.68 | 1.5831 / 59.4 | element 3, asphere |
| 8 | 2.568 | 0.18 | air | asphere |
| 9 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 10 | infinity | 0.1 | air |  |
| 11 | infinity | 0.5 | 1.4714 / 65.2 |  |
| 12 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.21269 | 2.5354E-02 | 5.1217E-02 | -5.9367E-02 | 1.6671E-01 | -5.4421E-02 | -5.0297E-02 | 0 |
| 4 | 5.3183 | 3.8866E-02 | -1.6114E-01 | 5.5595E-01 | 1.5889E-02 | -3.3486E+00 | 6.0251E+00 | 0 |
| 5 | 22.604 | -1.3724E-01 | 1.0528E-01 | -3.022E-01 | 7.5871E-02 | -8.2806E-01 | 2.2983E+00 | -1.9669E+00 |
| 6 | -20.092 | -1.0906E-01 | 9.8257E-02 | -6.1897E-02 | -3.6697E-02 | -1.0376E-03 | 9.2352E-02 | -5.1148E-02 |
| 7 | -28.171 | -1.7472E-01 | 4.0236E-02 | 1.9907E-03 | 2.6041E-03 | -2.6347E-04 | -5.3847E-04 | 9.3487E-05 |
| 8 | -7.2818 | -1.0993E-01 | 2.6273E-02 | -1.1106E-02 | 2.1326E-03 | 1.5579E-04 | -1.2433E-04 | 1.5264E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.68 | mm | 0.0147 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.19 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.24 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
