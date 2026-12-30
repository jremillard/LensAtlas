# Camera lens, 5 elements, 4.46 mm, f/2.8

- lens: US6339508B1/embodiment-11
- source: US6339508B1
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.46
- f_number: 2.8
- half_field_deg: 33.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 5
elements and 2 aspheric surfaces. The focal length is 4.46 mm at f/2.8, with a half field of 33.7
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
- Half field: 33.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 331.274 | 0.97 | 1.58313 / 59.46 | element 1 |
| 2 | 4.498 | 8.19 | air | asphere |
| 3 | infinity | 1 | air | stop |
| 4 | 32.504 | 1.52 | 1.7859 / 44.2 | element 2 |
| 5 | -14.192 | 3.38 | air |  |
| 6 | 5.414 | 3.3 | 1.60311 / 60.64 | element 3 |
| 7 | -9.668 | 0.8 | 1.7847 / 26.29 | element 4 |
| 8 | 5.633 | 1.83 | air |  |
| 9 | 6.853 | 2.37 | 1.58913 / 61.28 | element 5 |
| 10 | -10.837 | 1.25 | air | asphere |
| 11 | infinity | 0.83 | 1.51633 / 64.14 |  |
| 12 | infinity | 1.33 | 1.54771 / 62.84 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.62 | 1.51633 / 64.14 |  |
| 15 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.109E-03 | 4.5664E-05 | -6.2569E-06 | 0 |
| 10 | 0 | 2.8944E-03 | -1.2487E-04 | 1.605E-05 | -5.7076E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.46 | mm | 0.0178 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
