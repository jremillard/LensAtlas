# Camera lens, 6 elements, 4.53 mm, f/2.8

- lens: US6339508B1/embodiment-9
- source: US6339508B1
- example: Embodiment 9, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.53
- f_number: 2.8
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and one aspheric surface. The focal length is 4.53 mm at f/2.8, with a half field of 36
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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.243 | 0.8 | 1.48749 / 70.23 | element 1 |
| 2 | 5.737 | 1.53 | air |  |
| 3 | 80.379 | 0.8 | 1.48749 / 70.23 | element 2 |
| 4 | 7.142 | 9.2 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -76.066 | 1.5 | 1.801 / 34.97 | element 3 |
| 7 | -9.737 | 1.6 | air |  |
| 8 | 5.35 | 3.32 | 1.60311 / 60.64 | element 4 |
| 9 | -6.961 | 0.8 | 1.80518 / 25.42 | element 5 |
| 10 | 7.255 | 3.48 | air |  |
| 11 | 11 | 2.07 | 1.58913 / 61.28 | element 6 |
| 12 | -10.135 | 0.48 | air | asphere |
| 13 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.61 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | 2.0496E-03 | -8.3731E-05 | 1.3273E-05 | -5.1232E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.53 | mm | 0.0181 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the name A6 twice in the list of surface 12. The second value is the term A8:
  the other embodiments and the traced rays show it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
