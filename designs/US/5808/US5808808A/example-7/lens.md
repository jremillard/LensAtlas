# Wide-angle lens, 4 elements, 16 mm, f/3.55

- lens: US5808808A/example-7
- source: US5808808A
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16
- f_number: 3.55
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 4
elements and 4 aspheric surfaces. The focal length is 16 mm at f/3.55, with a half field of 53.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.1706 | 2.323 | 1.48749 / 70.21 | element 1, asphere |
| 2 | 10.6939 | 23.441 | air | asphere |
| 3 | infinity | 0.9 | air | stop |
| 4 | 10.7198 | 3.615 | 1.80518 / 25.43 | element 2 |
| 5 | 6.1085 | 5.799 | 1.6516 / 55.53 | element 3 |
| 6 | -45.1276 | 9.973 | air | asphere |
| 7 | -7.7057 | 2 | 1.497 / 53.2 | element 4 |
| 8 | -13.4686 | 7.018967 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.2312E-05 | -1.5072E-07 | 2.4601E-11 | 3.1847E-13 |
| 2 | 0 | 6.8036E-05 | 4.2836E-08 | 3.6268E-09 | -1.8914E-11 |
| 6 | 0 | 1.3775E-04 | -1.3791E-06 | 8.6193E-08 | -2.0787E-09 |
| 8 | 0 | 5.5436E-05 | 3.045E-07 | -5.4491E-09 | 4.7004E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16 | mm | 0.064 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
