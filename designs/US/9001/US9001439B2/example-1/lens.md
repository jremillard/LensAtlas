# Wide-angle lens, 4 elements, 3.13 mm, f/2.8

- lens: US9001439B2/example-1
- source: US9001439B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.13
- f_number: 2.8
- half_field_deg: 80.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and 8
aspheric surfaces. The focal length is 3.13 mm at f/2.8, with a half field of 80.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.022 | 0.9 | 1.544 / 55.5 | element 1, asphere |
| 2 | 36.316 | 2.15 | air | asphere |
| 3 | -13.337 | 1 | 1.544 / 55.5 | element 2, asphere |
| 4 | -7.152 | 0.09 | air | asphere |
| 5 | 14.685 | 1 | 1.636 / 23.9 | element 3, asphere |
| 6 | -37.79 | 0.35 | air | asphere |
| 7 | infinity | 0.5 | air | stop |
| 8 | 3.751 | 0.85 | 1.544 / 55.5 | element 4, asphere |
| 9 | -4.549 | 2.48 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -3.528E-04 | 2.507E-06 | -3.053E-08 | -1.32E-09 | 1.168E-09 |
| 2 | 0 | 5.781E-03 | -9.955E-05 | 1.217E-05 | 8.349E-06 | 1.168E-09 |
| 3 | 0 | 7.208E-04 | -6.424E-04 | 0 | 0 | 0 |
| 4 | 0 | 9.683E-03 | 8.629E-03 | 0 | 0 | 0 |
| 5 | 0 | 1.927E-02 | 1.505E-02 | 0 | 0 | 0 |
| 6 | -42.26 | 1.86E-02 | 5.481E-03 | 0 | 0 | 0 |
| 8 | 0 | -8.159E-03 | 6.618E-03 | 0 | 0 | 0 |
| 9 | 0 | -2.319E-02 | 1.532E-02 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.13 | mm | 0.0125 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
