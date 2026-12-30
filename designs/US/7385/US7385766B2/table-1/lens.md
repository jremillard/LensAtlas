# Zoom lens, 12 elements, 1 mm, f/2.86

- lens: US7385766B2/table-1
- source: US7385766B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.86
- half_field_deg: 36.69
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and image
capturing apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 1 mm at
f/2.86, with a half field of 36.69 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.685 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3535 | 0.272 | 1.90366 / 31.1 | element 1 |
| 2 | 6.6271 | 0.956 | 1.497 / 81.6 | element 2 |
| 3 | -68.6237 | 0.038 | air |  |
| 4 | 6.2777 | 0.798 | 1.603 / 65.5 | element 3 |
| 5 | 33.5232 | 0.169 | air |  |
| 6 | 33.5232 | 0.113 | 1.883 / 40.8 | element 4 |
| 7 | 1.9369 | 0.744 | air |  |
| 8 | -5.588 | 0.131 | 1.755 / 52.3 | element 5 |
| 9 | 5.9909 | 0.188 | air |  |
| 10 | 4.3925 | 0.349 | 1.94596 / 18 | element 6 |
| 11 | 27.3383 | 7.929 | air |  |
| 12 | infinity | 0.225 | air | stop |
| 13 | 4.5071 | 0.197 | 1.58313 / 59.5 | element 7, asphere |
| 14 | 79.4707 | 1.44 | air |  |
| 15 | 25.1784 | 0.28 | 1.6968 / 55.3 | element 8 |
| 16 | -1.9802 | 0.075 | 1.7552 / 27.5 | element 9 |
| 17 | -4.1042 | 1.635 | air |  |
| 18 | 23.4952 | 0.094 | 1.883 / 40.8 | element 10 |
| 19 | 2.8167 | 0.282 | air |  |
| 20 | 3.0357 | 0.563 | 1.8208 / 42.7 | element 11, asphere |
| 21 | -2.1723 | 0.094 | 1.76182 / 26.6 | element 12 |
| 22 | -16.5286 | 1.668 | air |  |
| 23 | infinity | 0.391 | 1.5168 / 64.2 |  |
| 24 | infinity | 0.15166 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 13 | 0 | -8.22452E-03 | 4.06029E-04 |
| 20 | 0 | -4.14312E-03 | -4.1183E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.15 | mm | 0.006 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 11, 14, 17 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
