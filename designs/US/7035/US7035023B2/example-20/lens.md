# Miniature camera lens, 4 elements, 4.477 mm, f/4

- lens: US7035023B2/example-20
- source: US7035023B2
- example: Example 20, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.477
- f_number: 4
- half_field_deg: 28.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Canon Kabushiki Kaisha from the patent "Lens system". It has 4 elements
and 7 aspheric surfaces. The focal length is 4.477 mm at f/4, with a half field of 28.7 degrees.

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
- Half field: 28.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 2.197 | 1.06 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -1.513 | 0.3 | air | asphere |
| 4 | -0.776 | 0.7 | 1.58306 / 30.2 | element 2, asphere |
| 5 | -2.82 | 0.24 | air | asphere |
| 6 | -3.474 | 0.7 | 1.5247 / 56.2 | element 3, asphere |
| 7 | -3.335 | 0.1 | air | asphere |
| 8 | 2.675 | 1.13 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 4.125 | 1.71 | air | conic, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -22.9271 | 2.12657E-01 | -4.97671E-01 | 5.76067E-01 | -5.96599E-01 |
| 3 | -0.922112 | -1.85746E-01 | 6.0955E-02 | -8.36343E-02 | 5.44753E-03 |
| 4 | -0.767404 | -4.04114E-02 | 5.62222E-01 | -6.51192E-01 | 3.62743E-01 |
| 5 | -26.0203 | -1.1297E-01 | 2.30159E-01 | -1.35806E-01 | 3.44147E-02 |
| 6 | 8.72949 | 8.84236E-02 | -1.54275E-01 | 1.12406E-01 | -4.15953E-02 |
| 7 | -20.1151 | 5.2831E-02 | -5.6275E-02 | 1.83877E-02 | -2.96462E-03 |
| 8 | -0.98208 | -2.0881E-02 | 3.49537E-03 | -3.20603E-04 | 1.22336E-05 |
| 9 | -45.6042 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.477 | mm | 0.0179 | printed | lens table of Example 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
