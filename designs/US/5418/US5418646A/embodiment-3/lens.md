# Zoom lens, 9 elements, 3.65 to 29.2 mm, f/1.8 to 2.8

- lens: US5418646A/embodiment-3
- source: US5418646A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.65 to 29.2
- f_number: 1.8 to 2.8
- half_field_deg: 33.8 to 2.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system having a high
varifocal ratio". It has 9 elements and 3 aspheric surfaces. The focal length is 3.65 to 29.2 mm at
f/1.8 to 2.8, with a half field of 33.8 to 2.3 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.65 | 1.8 | 33.8 | 0.5 | 14.312 | 6.89 | 1.85 | 2.177 | 1.00011 |
| 2 | 10.32 | 2 | not given | 9.122 | 5.69 | 5.124 | 1.738 | 4.055 | 0.999889 |
| 3 | 29.2 | 2.8 | 2.3 | 13.812 | 1 | 1 | 3.028 | 6.889 | 0.99814 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.4187 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 17.1112 | 4.4302 | 1.60311 / 60.7 | element 2 |
| 3 | 109.0965 | 0.15 | air |  |
| 4 | 17.9502 | 2.129 | 1.58913 / 61.18 | element 3 |
| 5 | 47.6496 | d5 | air |  |
| 6 | 47.5915 | 0.7 | 1.6968 / 55.52 | element 4 |
| 7 | 4.2407 | 2.4114 | air |  |
| 8 | -32.931 | 0.7 | 1.60311 / 60.7 | element 5 |
| 9 | 13.4892 | 1.96 | 1.80518 / 25.43 | element 6 |
| 10 | 108.5932 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 5.1939 | 2.9144 | 1.58913 / 61.18 | element 7, asphere |
| 13 | -19.8462 | 0.1333 | air | asphere |
| 14 | 13.7521 | 0.8978 | 1.80518 / 25.43 | element 8 |
| 15 | 4.6304 | d15 | air |  |
| 16 | 11.3044 | 1.9 | 1.58913 / 61.18 | element 9 |
| 17 | -20.2531 | d17 | air |  |
| 18 | infinity | 4.5 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 1 | 1.48749 / 70.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -5.7161E-04 | 1.3706E-05 | -1.5716E-06 | 0 |
| 12 | 0 | -7.8389E-04 | -1.3233E-05 | 1.361E-07 | -2.8642E-08 |
| 13 | 0 | 3.8932E-04 | -3.1639E-06 | 3.8301E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.65 | mm | 0.0146 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 10.32 | mm | 0.0413 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 29.2 | mm | 0.117 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
