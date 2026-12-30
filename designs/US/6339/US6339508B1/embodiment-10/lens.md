# Camera lens, 6 elements, 4.67 mm, f/2.8

- lens: US6339508B1/embodiment-10
- source: US6339508B1
- example: Embodiment 10, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 2.8
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and 2 aspheric surfaces. The focal length is 4.67 mm at f/2.8, with a half field of 32.7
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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.551 | 0.8 | 1.48749 / 70.23 | element 1 |
| 2 | 6.14 | 1.32 | air |  |
| 3 | 147.959 | 0.8 | 1.48749 / 70.23 | element 2 |
| 4 | 7.145 | 8.2 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | 32.774 | 2.16 | 1.6935 / 53.2 | element 3 |
| 7 | -10.067 | 2.63 | air | asphere |
| 8 | 5.104 | 2.95 | 1.60311 / 60.64 | element 4 |
| 9 | -31.004 | 0.8 | 1.80518 / 25.42 | element 5 |
| 10 | 4.151 | 1.56 | air |  |
| 11 | 11.35 | 2.89 | 1.58913 / 61.28 | element 6 |
| 12 | -6.422 | 1.25 | air | asphere |
| 13 | infinity | 0.83 | 1.51633 / 64.14 |  |
| 14 | infinity | 1.33 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.03 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 2.1899E-04 | -7.1464E-06 | 1.0891E-06 | 0 |
| 12 | 0 | 1.5933E-03 | -5.7616E-05 | 7.7259E-06 | -3.8745E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the name A6 twice in the list of surface 12. The second value is the term A8:
  the other embodiments and the traced rays show it.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
