# Camera lens, 6 elements, 4.113 mm, f/1

- lens: US10656379B2/embodiment-2
- source: US10656379B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.113
- f_number: 1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has 6 elements
and 2 aspheric surfaces. The focal length is 4.113 mm at f/1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.94 | 0.352 | 2.1271 / 56.3 | element 1 |
| 2 | 2.31 | 0.286 | air | asphere |
| 3 | 3.727 | 0.447 | 1.514 / 56.8 | element 2, asphere |
| 4 | 12.601 | 0.227 | air |  |
| 5 | -1465.937 | 0.269 | 1.6035 / 20.5 | element 3 |
| 6 | -188.562 | 0.144 | air |  |
| 7 | -3.759 | 0.653 | 1.53 / 57.55 | element 4 |
| 8 | -1.655 | 0.057 | air |  |
| 9 | -1.723 | 0.249 | 2.0931 / 25.6 | element 5 |
| 10 | -3.829 | 0.238 | air |  |
| 11 | 1.559 | 1.014 | 1.6851 / 35.99 | element 6 |
| 12 | 1.78039 | 0.636 | air |  |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.615 | air | to the image |

Materials are index / Abbe number.

| surface | K | A12 | A14 | A16 |
|---|---|---|---|---|
| 2 | 0 | 1.065E+00 | 1.285E+00 | 0 |
| 3 | 0 | 1.175E+00 | 1.415E+00 | 1.605E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.113 | mm | 0.0165 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
