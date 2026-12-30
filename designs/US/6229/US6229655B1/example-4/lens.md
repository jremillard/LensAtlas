# Zoom lens, 6 elements, 5.4 mm, f/2.9

- lens: US6229655B1/example-4
- source: US6229655B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.4
- f_number: 2.9
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 6 elements and 3
aspheric surfaces. The focal length is 5.4 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.912 | 1.5 | 1.7545 / 51.57 | element 1 |
| 2 | 6.626 | 2.111 | air |  |
| 3 | 25.35 | 1 | 1.7545 / 51.57 | element 2 |
| 4 | 7.001 | 0.893 | air |  |
| 5 | 14.283 | 4.843 | 1.5834 / 30.23 | element 3, asphere |
| 6 | -45.283 | 15.765 | air | asphere |
| 7 | infinity | 1.5 | air | stop |
| 8 | 5.964 | 4.216 | 1.65656 / 55.63 | element 4 |
| 9 | -7.373 | 0.208 | air |  |
| 10 | -6.131 | 1.3 | 1.5834 / 30.23 | element 5 |
| 11 | 9.768 | 2.852 | air | asphere |
| 12 | -77.516 | 1.708 | 1.522 / 65.93 | element 6 |
| 13 | -8.818 | 1 | air |  |
| 14 | infinity | 3.4 | 1.54426 / 69.6 |  |
| 15 | infinity | 4.503278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.0348E-05 | 1.3458E-06 | 1.4476E-07 | 0 |
| 6 | 0 | -3.2219E-04 | -2.5483E-06 | -8.6784E-08 | 0 |
| 11 | 0 | 2.0489E-03 | 2.7321E-05 | 4.0971E-06 | -2.0451E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.4 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
