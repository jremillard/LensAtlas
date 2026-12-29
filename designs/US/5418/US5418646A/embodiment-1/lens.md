# Zoom lens, 10 elements, 5.15 to 60 mm, f/1.8 to 2.4

- lens: US5418646A/embodiment-1
- source: US5418646A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 60
- f_number: 1.8 to 2.4
- half_field_deg: 32.3 to 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
varifocal ratio". It has 10 elements and 2 aspheric surfaces. The focal length is 5.15 to 60 mm at
f/1.8 to 2.4, with a half field of 32.3 to 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15 | 1.8 | 32.3 | 0.8 | 23.73 | 6.14 | 3.98 | 2.37 | 1.262725 |
| 2 | 17 | 2.3 | not given | 13.142 | 11.388 | 1.5 | 5.625 | 5.365 | 1.28072 |
| 3 | 60 | 2.4 | 3 | 23.03 | 1.5 | 1.5 | 9.78 | 1.21 | 1.269412 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.09 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 23.626 | 5.49 | 1.60311 / 60.7 | element 2 |
| 3 | 409.879 | 0.15 | air |  |
| 4 | 27.826 | 2.62 | 1.60311 / 60.7 | element 3 |
| 5 | 73.08 | d5 | air |  |
| 6 | 73.08 | 1 | 1.6968 / 55.52 | element 4 |
| 7 | 6.607 | 4.93 | air |  |
| 8 | -24.055 | 0.8 | 1.48749 / 70.2 | element 5 |
| 9 | 13.156 | 2.55 | 1.80518 / 25.43 | element 6 |
| 10 | 45.9518 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 14.4743 | 2.92 | 1.66524 / 55.12 | element 7, asphere |
| 13 | 74.64 | 0.15 | air |  |
| 14 | 8.881 | 3.61 | 1.60311 / 60.7 | element 8 |
| 15 | -82.161 | 0.17 | air |  |
| 16 | 16.439 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 5.739 | d17 | air |  |
| 18 | 11.59 | 2.43 | 1.6968 / 55.52 | element 10 |
| 19 | 272.114 | d19 | air |  |
| 20 | infinity | 6 | 1.54771 / 62.83 |  |
| 21 | infinity | 1.21 | air |  |
| 22 | infinity | 0.75 | 1.48749 / 70.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -9.0419E-05 | -3.3074E-07 | -1.7322E-08 | 5.7903E-11 |
| 12 | 0 | -1.2676E-04 | 7.3007E-07 | -6.8593E-08 | 8.6365E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 17 | mm | 0.068 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
