# Camera lens, 7 elements, 23.937 mm, f/2

- lens: US7227694B2/embodiment-1
- source: US7227694B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.937
- f_number: 2
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Large aperture wide-angle lens and camera
including large aperture wide-angle lens". It has 7 elements and 4 aspheric surfaces. The focal
length is 23.937 mm at f/2, with a half field of 42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.9469 | 0.71 | 1.6727 / 32.1 | element 1 |
| 2 | 11.5703 | 2.819 | 1.883 / 40.8 | element 2 |
| 3 | 45.7265 | 0.1 | air |  |
| 4 | 12.4277 | 3.186 | 1.804 / 46.6 | element 3 |
| 5 | -897.7756 | 1.348 | air |  |
| 6 | infinity | 1.148 | air | stop |
| 7 | -94.2361 | 1 | 1.68893 / 31.1 | element 4, asphere |
| 8 | 117.2886 | 1.456 | air | asphere |
| 9 | -58.832 | 4.493 | 1.72916 / 54.7 | element 5 |
| 10 | -10.235 | 0.6 | air |  |
| 11 | -5.9747 | 1.315 | 1.49023 / 57.5 | element 6, asphere |
| 12 | -7.265 | 4.512 | air | asphere |
| 13 | -9.6408 | 1.189 | 1.59551 / 39.2 | element 7 |
| 14 | -41.8759 | 9.20715 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | -1.0929581 | -8.451916E-06 | -2.119101E-04 | 5.6798983E-06 | -7.0157173E-07 | 1.3737124E-06 | -2.1954871E-08 | -2.1846907E-08 |
| 8 | -1.1745065 | -2.4270428E-04 | 2.3731586E-04 | -5.079552E-06 | 1.1618334E-06 | 1.8827274E-06 | 1.1480476E-08 | -2.121393E-08 |
| 11 | -1.8035202 | -1.6985406E-04 | 1.0612901E-04 | 9.1805384E-06 | -9.6058596E-07 | -3.2069339E-07 | 2.3120167E-08 | 1.8683996E-09 |
| 12 | -0.2529906 | 6.0265826E-04 | 4.0221423E-04 | 6.0797677E-05 | -3.5940695E-06 | -9.738237E-07 | 3.9598525E-08 | 1.0416038E-08 |

| surface | A10 |
|---|---|
| 7 | -2.1154325E-10 |
| 8 | -4.325905E-10 |
| 11 | -4.2183078E-10 |
| 12 | -6.4297235E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.937 | mm | 0.0957 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
