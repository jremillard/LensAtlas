# Miniature camera lens, 4 elements, 4.645 mm, f/2.85

- lens: US8842378B2/example-3
- source: US8842378B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.645
- f_number: 2.85
- half_field_deg: 31.73
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
6 aspheric surfaces. The focal length is 4.645 mm at f/2.85, with a half field of 31.73 degrees.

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
- Half field: 31.73 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.663 | 0.7331 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -6.029 | 0.1748 | air | asphere |
| 4 | -1.767 | 0.3141 | 1.6142 / 26 | element 2 |
| 5 | -4.369 | 0.8962 | air |  |
| 6 | -1.636 | 0.6362 | 1.5847 / 29 | element 3, asphere |
| 7 | -1.925 | 0.05 | air | asphere |
| 8 | 1.3 | 0.4724 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.116 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 1.0047 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.3270325 | -2.963646E-03 | -4.917528E-02 | 9.75415E-02 | -1.004564E-01 | 0 | 0 | 0 |
| 3 | -8.039746 | -5.150944E-02 | -5.247068E-02 | 3.278602E-02 | -5.914838E-02 | 0 | 0 | 0 |
| 6 | -6.283229 | -1.582275E-01 | -2.449629E-02 | -1.052557E-01 | -1.038348E-01 | 4.941694E-02 | 8.339438E-02 | -1.131806E-01 |
| 7 | 0.2360634 | 9.188514E-03 | -2.048402E-03 | -2.086958E-02 | 7.115067E-03 | 1.389927E-03 | -1.191326E-03 | 5.152975E-04 |
| 8 | -3.139332 | -1.388668E-01 | 4.335681E-02 | -2.127754E-03 | -1.657294E-03 | 7.108948E-05 | 7.601098E-05 | -1.436767E-05 |
| 9 | -3.152212 | -1.258348E-01 | 3.649518E-02 | -3.777574E-03 | -5.465368E-04 | 6.847761E-05 | 2.155501E-05 | -4.608296E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.645 | mm | 0.0186 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
