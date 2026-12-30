# Wide-angle lens, 5 elements, 20.05 mm, f/3.5

- lens: US5808808A/example-5
- source: US5808808A
- example: Example 5, in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.05
- f_number: 3.5
- half_field_deg: 47.17
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Olympus Optical Co., Ltd. from the patent "Wide-angle lens system". It has 5
elements and 3 aspheric surfaces. The focal length is 20.05 mm at f/3.5, with a half field of 47.17
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.17 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.8162 | 1.9 | 1.62045 / 38.12 | element 1, asphere |
| 2 | 11.4888 | 9.506 | air |  |
| 3 | 72.1434 | 2.5 | 1.6968 / 55.53 | element 2 |
| 4 | -94.997 | 9.54 | air |  |
| 5 | infinity | 1.54 | air | stop |
| 6 | 9.7367 | 2.053 | 1.80518 / 25.43 | element 3 |
| 7 | 7.0012 | 3.192 | 1.48749 / 70.21 | element 4 |
| 8 | -23.4907 | 10.77 | air | asphere |
| 9 | -7.0641 | 2 | 1.68893 / 31.08 | element 5 |
| 10 | -15.9356 | 7.016958 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.2473E-05 | -1.8729E-09 | 4.3622E-11 | 3.1518E-14 |
| 8 | 0 | 1.0234E-04 | 2.4585E-07 | -2.8007E-08 | 9.4508E-10 |
| 10 | 0 | -1.0922E-05 | 6.7658E-08 | -2.4908E-09 | 1.38E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.05 | mm | 0.0802 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
