# Zoom lens, 11 elements, 28.2704 to 85.3776 mm, f/3.3 to 7.9

- lens: US5666229A/embodiment-27
- source: US5666229A
- example: Embodiment 27, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.2704 to 85.3776
- f_number: 3.3 to 7.9
- half_field_deg: 37.9 to 13.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and one aspheric surface. The focal length is 28.2704 to 85.3776 mm at f/3.3 to 7.9, with a
half field of 37.9 to 13.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.2704 | 3.3 | 37.9 | 1.8838 | 3.1102 | 1.2558 | 6.7029 | 7.7417 |
| 2 | 50.1532 | 5.2 | 22.9 | 6.3577 | 2.5346 | 1.8314 | 3.0019 | 22.7359 |
| 3 | 85.3776 | 7.9 | 13.9 | 8.6719 | 1.2558 | 3.1102 | 1.2558 | 43.6537 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.5991 | 1.256 | 1.80518 / 25.35 | element 1 |
| 2 | 19.2911 | 1.256 | air |  |
| 3 | 15.7512 | 5.023 | 1.62041 / 60.14 | element 2 |
| 4 | 79.9184 | d4 | air |  |
| 5 | -119.9705 | 1.256 | 1.713 / 53.93 | element 3 |
| 6 | 12.3679 | 0.65 | air |  |
| 7 | 12.9708 | 2.594 | 1.80518 / 25.35 | element 4 |
| 8 | 47.6524 | 1.514 | air |  |
| 9 | -25.3109 | 1.256 | 1.79668 / 45.37 | element 5 |
| 10 | 91.0879 | d10 | air |  |
| 11 | 25.6795 | 1.758 | 1.58913 / 61.09 | element 6, asphere |
| 12 | -27.079 | d12 | air |  |
| 13 | infinity | 1.884 | air | stop |
| 14 | 53.9015 | 3.516 | 1.5186 / 69.98 | element 7 |
| 15 | -7.0331 | 1.507 | 1.80518 / 25.35 | element 8 |
| 16 | -10.4195 | d16 | air |  |
| 17 | -24.4187 | 2.637 | 1.80518 / 25.35 | element 9 |
| 18 | -13.2691 | 0.126 | air |  |
| 19 | -19.3608 | 1.256 | 1.84042 / 43.35 | element 10 |
| 20 | -55.4415 | 4.096 | air |  |
| 21 | -9.4419 | 1.507 | 1.713 / 53.93 | element 11 |
| 22 | -57.7526 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1 | -1.25E-04 | -5.128E-07 | 3.764E-09 | -1.856E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.2704 | mm | 0.113 | printed | lens table of Embodiment 27 in text.md |
| f_2 | focal length | position 2 | 50.1532 | mm | 0.201 | printed | lens table of Embodiment 27 in text.md |
| f_3 | focal length | position 3 | 85.3776 | mm | 0.342 | printed | lens table of Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
