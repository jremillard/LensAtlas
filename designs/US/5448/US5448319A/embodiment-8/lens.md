# Camera lens, 3 elements, 7 mm, f/8

- lens: US5448319A/embodiment-8
- source: US5448319A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Optical system for monitor cameras to be
mounted on vehicles". It has 3 elements and one aspheric surface. The focal length is 7 mm at f/8,
with a half field of 31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.6732 | 1 | 1.48749 / 70.2 | element 1 |
| 2 | 3.7831 | 9.5367 | air | asphere |
| 3 | infinity | 0.7164 | air | stop |
| 4 | 5.0314 | 2.4019 | 1.84666 / 23.78 | element 2 |
| 5 | 2.7656 | 3.6106 | 1.48749 / 70.2 | element 3 |
| 6 | -6.4383 | 7.1787 | air |  |
| 7 | infinity | 4.53 | 1.54771 / 62.83 |  |
| 8 | infinity | 0.8 | 1.5242 / 70.2 |  |
| 9 | infinity | 1.000524 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -9.9376E-04 | 1.1082E-05 | -1.01E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The table heading prints the image distance behind the last surface as S = 1.
