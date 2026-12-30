# Camera lens, 7 elements, 3.563 mm

- lens: US10295794B2/embodiment-7
- source: US10295794B2
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.563
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has 7 elements
and 3 aspheric surfaces. The focal length is 3.563 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.077 | 0.488 | 1.545 / 54.6 | element 1 |
| 2 | 2238.251 | 0.032 | air | asphere |
| 3 | 3.053 | 0.273 | 1.661 / 20.4 | element 2, asphere |
| 4 | 1.837 | 0.365 | air | asphere |
| 5 | 21.22 | 0.238 | 1.64 / 23.5 | element 3 |
| 6 | 34.553 | 0.031 | air |  |
| 7 | -14.43 | 0.588 | 1.545 / 54.6 | element 4 |
| 8 | -38.361 | 0.118 | air |  |
| 9 | 3.77 | 0.317 | 1.535 / 56.1 | element 5 |
| 10 | 4.865 | 0.141 | air |  |
| 11 | 1.984 | 0.97 | 1.535 / 56.1 | element 6 |
| 12 | 7.899 | 0.506 | air |  |
| 13 | 2.990298122 | 0.075 | 2.104 / 17 | element 7 |
| 14 | 2.025244135 | 0.201 | air |  |
| 15 | infinity | 0.11 | 2.1042 / 17.02 |  |
| 16 | infinity | 0.486 | air | to the image |

Materials are index / Abbe number.

| surface | K | A12 | A14 | A16 |
|---|---|---|---|---|
| 2 | 0 | 6.75E-01 | 1.015E+00 | 0 |
| 3 | 0 | 3.5E-02 | 3.55E-01 | 9.45E-01 |
| 4 | 0 | 3.45E-01 | 4.85E-01 | 9.05E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.563 | mm | 0.0143 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
