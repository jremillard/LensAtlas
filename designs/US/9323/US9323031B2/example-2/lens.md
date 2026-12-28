# Wide-angle lens, 7 elements, 2.14 mm, f/2.3

- lens: US9323031B2/example-2
- source: US9323031B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.14
- f_number: 2.3
- half_field_deg: 54.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 2 aspheric surfaces. The focal length is 2.14 mm at f/2.3, with a half field of
54.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.6153 | 1 | 1.79999 / 48 | element 1 |
| 2 | 3.346 | 1.49 | air |  |
| 3 | -214748.3648 | 1.28 | 1.79979 / 48.02 | element 2, asphere |
| 4 | 3.0602 | 1.48 | air | asphere |
| 5 | 16.9089 | 2.11 | 1.95 / 18.74 | element 3 |
| 6 | -16.9089 | 0.1 | air |  |
| 7 | 4.3159 | 0.8 | 1.94999 / 17.64 | element 4 |
| 8 | 2.8027 | 0.21 | air |  |
| 9 | 3.4472 | 2.26 | 1.51796 / 67.2 | element 5 |
| 10 | -3.4472 | 0.1 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 5.5796 | 2.15 | 1.5519 / 72.02 | element 6 |
| 13 | -5.5796 | 0.38 | air |  |
| 14 | -2.8027 | 0.8 | 1.94999 / 17.64 | element 7 |
| 15 | -4.3159 | 0.5 | air |  |
| 16 | infinity | 1 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.41 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.835869E-02 | -7.974517E-02 | 1.830611E-01 | -1.951829E-01 | 9.658056E-02 | -6.151822E-03 | -1.438543E-02 |
| 4 | 0 | 3.18682E-02 | -1.377819E-01 | 6.484797E-01 | -1.865274E+00 | 3.507128E+00 | -4.000801E+00 | 2.343891E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | 5.5266E-03 | -6.729285E-04 | -3.712928E-05 | 1.083675E-04 | -3.057006E-05 | -1.751666E-06 | -4.172923E-06 |
| 4 | -2.406158E-01 | -3.037823E-01 | -1.070423E-01 | 1.897931E-01 | -3.874901E-02 | 3.313051E-02 | -6.370088E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | -6.594628E-07 | 2.880725E-06 | -1.05029E-06 | 1.138759E-07 |
| 4 | 3.575589E-02 | -6.496675E-03 | -4.493069E-04 | 1.948368E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.14 | mm | 0.00856 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.57 | mm | 0.0103 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
