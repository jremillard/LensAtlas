# Camera lens, 11 elements, 12.55 mm

- lens: US7215481B2/example-2
- source: US7215481B2
- example: Example 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.55
- f_number: not given
- half_field_deg: 40.77
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Taking lens, and imaging device incorporating
the same". It has 11 elements and 2 aspheric surfaces. The focal length is 12.55 mm, with a half
field of 40.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 40.77 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.7869 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 16.2237 | 7.1717 | air |  |
| 3 | 41.7532 | 3.5469 | 1.80518 / 25.42 | element 2 |
| 4 | 103.0721 | 0.15 | air |  |
| 5 | 25.9065 | 2 | 1.48749 / 70.23 | element 3 |
| 6 | 10.6696 | 17.05685 | air | asphere |
| 7 | 95.4643 | 4.5445 | 1.57501 / 41.5 | element 4 |
| 8 | -10.1692 | 2 | 1.7725 / 49.6 | element 5 |
| 9 | 193.6844 | 0.1 | air |  |
| 10 | 42.5027 | 2.6873 | 1.80518 / 25.42 | element 6 |
| 11 | -128.1902 | 4.5268 | air |  |
| 12 | infinity | 6.11814 | air | stop |
| 13 | -35.0299 | 2 | 1.80518 / 25.42 | element 7 |
| 14 | 27.1767 | 4.7099 | 1.58913 / 61.14 | element 8 |
| 15 | -38.0739 | 0.15 | air |  |
| 16 | 47.8802 | 4.1653 | 1.58913 / 61.14 | element 9 |
| 17 | -36.6897 | 0.15 | air | asphere |
| 18 | -68.0376 | 2 | 1.80518 / 25.42 | element 10 |
| 19 | -172.149 | 4.2606 | 1.7725 / 49.6 | element 11 |
| 20 | -24.2548 | 30 | air |  |
| 21 | infinity | 4.2 | 1.51633 / 64.14 |  |
| 22 | infinity | 2.5069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -0.4515 | -4.6778E-05 | -3.461E-07 | -2.6741E-09 |
| 17 | 0 | 2.9864E-05 | 8.1338E-09 | 1.9789E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.55 | mm | 0.0502 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 35.277 | mm | 0.141 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 11, 12, 20 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
