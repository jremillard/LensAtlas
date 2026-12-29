# Camera lens, 15 elements, 24.7 mm, f/3.6

- lens: US5606459A/embodiment-3
- source: US5606459A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.7
- f_number: 3.6
- half_field_deg: 42.04
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "High magnification zoom lens". It has 15
elements and one aspheric surface. The focal length is 24.7 mm at f/3.6, with a half field of 42.04
degrees.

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
- Half field: 42.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.357 | 1.7 | 1.80458 / 25.5 | element 1 |
| 2 | 43.966 | 7.5 | 1.5186 / 69.9 | element 2 |
| 3 | 790.942 | 0.1 | air |  |
| 4 | 37.237 | 5 | 1.7481 / 52.3 | element 3 |
| 5 | 92.335 | 1.3119 | air |  |
| 6 | 94.977 | 1.3 | 1.78797 / 47.5 | element 4, asphere |
| 7 | 12.884 | 5 | air |  |
| 8 | -55.179 | 2 | 1.78797 / 47.5 | element 5 |
| 9 | 21.41 | 4 | 1.64831 / 33.7 | element 6 |
| 10 | -33.668 | 2.3165 | air |  |
| 11 | -18.911 | 1.3 | 1.7481 / 52.3 | element 7 |
| 12 | 51.636 | 2.9 | 1.80458 / 25.5 | element 8 |
| 13 | -59.587 | 15.0314 | air |  |
| 14 | 47.752 | 3.2 | 1.51835 / 60.3 | element 9 |
| 15 | -38.918 | 0.1 | air |  |
| 16 | 26.142 | 4.8 | 1.51454 / 54.6 | element 10 |
| 17 | -27.534 | 1.5 | 1.80384 / 33.9 | element 11 |
| 18 | 286.264 | 12.3217 | air |  |
| 19 | 45.814 | 4 | 1.5168 / 64.1 | element 12 |
| 20 | -40.022 | 0.5 | air |  |
| 21 | -586.603 | 2.1 | 1.79504 / 28.6 | element 13 |
| 22 | 15.189 | 6 | 1.61293 / 37 | element 14 |
| 23 | -32.548 | 2.4686 | air |  |
| 24 | -16.722 | 1.5 | 1.78797 / 47.5 | element 15 |
| 25 | -30.017 | 38.21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 6 | 0 | 1.083E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.7 | mm | 0.0988 | printed | lens table of Embodiment 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.2082 | mm | 0.153 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 10, 13, 18, 23 of the patent is variable. The lens is given at one
  setting only, the first that the patent prints.
