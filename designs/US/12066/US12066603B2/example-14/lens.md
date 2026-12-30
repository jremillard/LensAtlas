# Camera lens, 10 elements, 0.593 mm, f/3.66

- lens: US12066603B2/example-14
- source: US12066603B2
- example: Example 14, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.59329 to 0.60659
- f_number: 3.6591 to 3.6799
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by OLYMPUS CORPORATION from the patent "Wide-angle optical system including three lens
units of −++ refractive powers, and image pickup apparatus using the same". It has 10 elements and 3
aspheric surfaces. The focal length is 0.593 mm at f/3.66.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | object distance | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 0.59329 | 3.6591 | 12 | 0.30000 | 0.87000 |
| 2 | 0.60659 | 3.6799 | 2.3 | 0.73415 | 0.43585 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883 / 40.76 | element 1 |
| 2 | 0.6059 | 0.5726 | air | asphere |
| 3 | -2.2791 | 0.3 | 1.7725 / 49.6 | element 2 |
| 4 | 2.2 | 0.6 | 1.84666 / 23.78 | element 3 |
| 5 | -5.1712 | d5 | air |  |
| 6 | 1.1177 | 0.5146 | 1.51633 / 64.14 | element 4, asphere |
| 7 | 1.2614 | d7 | air | asphere |
| 8 | 2.4878 | 0.38 | 1.72916 / 54.68 | element 5 |
| 9 | infinity | 0.1 | air |  |
| 10 | infinity | 0.1 | air | stop |
| 11 | 1.7 | 0.25 | 1.80518 / 25.42 | element 6 |
| 12 | 1.0712 | 0.5 | 1.497 / 81.54 | element 7 |
| 13 | infinity | 0.2 | air |  |
| 14 | 1.4815 | 0.7 | 1.497 / 81.54 | element 8 |
| 15 | -0.9675 | 0.4036 | 1.883 / 40.76 | element 9 |
| 16 | -9.2037 | 0.2 | air |  |
| 17 | infinity | 0.4 | 1.494 / 75.01 |  |
| 18 | infinity | 0.7801 | air |  |
| 19 | 1.6195 | 0.6259 | 1.6968 / 55.53 | element 10 |
| 20 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.0264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.9794 | 1.7134E+00 | -3.73E+00 | 7.508E+00 | -5.6418E+00 | -1.6099E-08 |
| 6 | 0 | -1.2803E-01 | 0 | 0 | 0 | 0 |
| 7 | 0 | -1.0352E-01 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.59329 | mm | 0.00237 | printed | various data of the example in text.md |
| f_2 | focal length | position 2 | 0.60659 | mm | 0.00243 | printed | various data of the example in text.md |
| m_1 | magnification | position 1 | -0.046655 |  | 0.00047 | printed | various data of the example in text.md |
| m_2 | magnification | position 2 | -0.201619 |  | 0.002 | printed | various data of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints two settings, the far point (position 1) and the near point (position 2) of the
  object. The object distance counts from surface 1.
