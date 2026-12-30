# Zoom lens, 10 elements, 25.5 to 48.8 mm, f/4.14 to 5.57

- lens: US5668668A/embodiment-6
- source: US5668668A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.5 to 48.8
- f_number: 4.14 to 5.57
- half_field_deg: 41.45 to 23.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 10
elements and one aspheric surface. The focal length is 25.5 to 48.8 mm at f/4.14 to 5.57, with a
half field of 41.45 to 23.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d11 | d20 |
|---|---|---|---|---|---|---|
| 1 | 25.5 | 4.14 | 41.455 | 30.70235 | 4.4886 | 46.976141 |
| 2 | 35 | 4.7 | 31.85 | 14.23426 | 12.19658 | 55.736162 |
| 3 | 48.8 | 5.57 | 23.895 | 0.97971 | 11.98281 | 69.204284 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 208.6765 | 3 | 1.603 / 65.4 | element 1 |
| 2 | -623.7782 | 0.0548 | air |  |
| 3 | 210.5357 | 2.5 | 1.603 / 65.4 | element 2 |
| 4 | 19.9725 | 5.5 | air | asphere |
| 5 | 42.5624 | 1.2 | 1.79668 / 45.4 | element 3 |
| 6 | 20.4141 | 5.6 | air |  |
| 7 | 24.8382 | 4 | 1.73038 / 25.5 | element 4 |
| 8 | 53.0935 | d8 | air |  |
| 9 | 1084.4533 | 1.6 | 1.67025 / 57.5 | element 5 |
| 10 | -27.9749 | 0.7 | 1.79504 / 28.6 | element 6 |
| 11 | -45.7106 | d11 | air |  |
| 12 | infinity | 0.2 | air | stop |
| 13 | 16.7266 | 3.0018 | 1.65128 / 38.2 | element 7 |
| 14 | 41.3336 | 1.2876 | air |  |
| 15 | -45.91 | 6.1272 | 1.74 / 28.2 | element 8 |
| 16 | 22.3961 | 1.769 | air |  |
| 17 | 90.042 | 3.6026 | 1.51823 / 58.9 | element 9 |
| 18 | -21.8614 | 0.8623 | air |  |
| 19 | 457.3628 | 4.043 | 1.58144 / 40.8 | element 10 |
| 20 | -77.1791 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.0813 | -7.5E-06 | -1.0998E-08 | -9.0408E-12 | -1.6277E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.5 | mm | 0.102 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
