# Camera lens, 4 elements, 33.894 mm, f/2.89

- lens: US6236522B1/example-1
- source: US6236522B1
- example: Example 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.894
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 4
elements and one aspheric surface. The focal length is 33.894 mm at f/2.89.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.8994 | 2.7 | 1.79952 / 42.22 | element 1 |
| 2 | 53.1702 | 0.92 | air |  |
| 3 | -53.2307 | 1 | 1.72825 / 28.46 | element 2 |
| 4 | 12.1038 | 1.6 | air |  |
| 5 | infinity | 0.89 | air | stop |
| 6 | 97.8497 | 2.3 | 1.7859 / 44.19 | element 3 |
| 7 | -20.0503 | 10.6266 | air |  |
| 8 | -9.7888 | 1.4 | 1.34 / 90 | element 4 |
| 9 | -11.2974 | 16.499123 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 5.9332E-05 | -1.0847E-06 | 1.4931E-08 | -7.8384E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.894 | mm | 0.136 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.5 | mm | 0.066 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
