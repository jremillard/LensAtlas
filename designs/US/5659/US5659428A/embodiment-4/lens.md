# Zoom lens, 6 elements, 28.7 to 77.5 mm, f/3.6 to 8.1

- lens: US5659428A/embodiment-4
- source: US5659428A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.7 to 77.5
- f_number: 3.6 to 8.1
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co. Ltd. from the patent "Zoom lens system". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.7 to 77.5 mm at f/3.6 to 8.1. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.7 | 3.6 | not given | 19.04 | 9.725 | 9.457873 |
| 2 | 50 | 6 | not given | 13.941 | 3.962 | 30.472528 |
| 3 | 77.5 | 8.1 | not given | 4.052 | 3.6 | 45.240509 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -162.844 | 1 | 1.801 / 46.54 | element 1 |
| 2 | 18.91 | 1.131 | air |  |
| 3 | 21.538 | 5 | 1.8075 / 35.43 | element 2 |
| 4 | 85.222 | d4 | air |  |
| 5 | 8.644 | 5 | 1.48749 / 70.44 | element 3 |
| 6 | -26.098 | 0.627 | air |  |
| 7 | -12.255 | 2.8 | 1.7569 / 31.79 | element 4, asphere |
| 8 | -23.577 | d8 | air | asphere |
| 9 | -19.973 | 3.35 | 1.5834 / 30.23 | element 5, asphere |
| 10 | -15.799 | 4.6 | air |  |
| 11 | -10 | 1 | 1.618 / 63.39 | element 6 |
| 12 | -50.713 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 7 | 0 | 0 | 4.1138E-04 | 0 | 1.6208E-06 | 0 | -3.5351E-08 | 0 |
| 8 | 0 | 0 | 5.1772E-04 | 0 | 4.1869E-06 | 0 | 3.0548E-08 | 0 |
| 9 | 0 | 5.5964E-05 | 5.7015E-05 | -1.6593E-06 | -3.1963E-07 | -3.4509E-08 | 4.0595E-08 | -2.1819E-09 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 7 | -3.2191E-10 | 0 | 0 |
| 8 | 1.4342E-10 | 0 | 0 |
| 9 | -9.9837E-11 | -1.5082E-12 | 7.9424E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.7 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
