# Miniature camera lens, 2 elements, 2.363 mm, f/4

- lens: US9971130B1/table-1
- source: US9971130B1
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.363
- f_number: 4
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Industrial Technology Research Institute from the patent "Composite array
camera lens module". It has 2 elements and 4 aspheric surfaces. The focal length is 2.363 mm at f/4,
with a half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 3 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8197 | 0.9361 | 1.4925 / 59.37 | element 1, asphere |
| 2 | -2.9142 | -0.0098 | air | asphere |
| 3 | infinity | 0.3112 | air | stop |
| 4 | 41.6552 | 0.5748 | 1.4925 / 59.37 | element 2, asphere |
| 5 | -3.6837 | 0.9397 | air | asphere |
| 6 | infinity | 0.5 | 1.5231 / 54.49 |  |
| 7 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.3084 | -4.65E-02 | 3.658E-01 | -2.2675E+00 | 4.7485E+00 |
| 2 | -9.6766 | 1.544E-01 | -2.4859E+00 | 3.98522E+01 | -2.197646E+02 |
| 4 | 10902.9874 | 3.358E-01 | 2.2129E+00 | -2.35445E+01 | 7.49136E+01 |
| 5 | 35.6829 | 4.285E-01 | 2.355E-01 | 1.415E+00 | -5.681E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3627 | mm | 0.00945 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
