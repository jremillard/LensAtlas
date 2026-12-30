# Miniature camera lens, 3 elements, 1 mm, f/2.8

- lens: US10634883B2/table-4
- source: US10634883B2
- example: TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 82.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 82.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.94 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 82.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.53110 / 56.00 | element 1 |
| 2 | 0.785 | 0.69 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.660 | 1.01 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.016 | 0.13 | air | asphere |
| 7 | -6.381 | 0.79 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.320 | 1.65 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.506 | 2.49303E-02 | -1.65804E-01 | -8.17929E-03 |
| 5 | 0 | 4.06863E-03 | -2.77862E-02 | 4.96505E-02 |
| 6 | 0 | 2.08893E-01 | -1.46238E-02 | -4.37321E-04 |
| 7 | 0 | 5.56857E-03 | 6.85067E-02 | -5.19155E-02 |
| 8 | 0 | 2.82204E-02 | 4.65747E-02 | 3.51238E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00501 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.3 deg | 1.23 | mm | 0.0246 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
