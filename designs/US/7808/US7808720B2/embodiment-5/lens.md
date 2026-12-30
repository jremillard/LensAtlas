# Zoom lens, 6 elements, 6.2 to 18.6 mm, f/2.6 to 5.6

- lens: US7808720B2/embodiment-5
- source: US7808720B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 18.6
- f_number: 2.6 to 5.6
- half_field_deg: 30.9 to 11.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Standard zoom lens system". It has 6 elements and 6
aspheric surfaces. The focal length is 6.2 to 18.6 mm at f/2.6 to 5.6, with a half field of 30.9 to
11.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 2.6 | 30.9 | 11.82 | 3.16 | 2.79 | 0.594924 |
| 2 | 10.8 | 3.9 | 18.2 | 5.86 | 9.09 | 1.45 | 0.587616 |
| 3 | 18.6 | 5.6 | 11.1 | 1.1 | 15.65 | 1.2 | 0.591023 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.227 | 0.7 | 1.6968 / 55.5 | element 1 |
| 2 | 7.384 | 1.15 | air |  |
| 3 | 14.744 | 1.67 | 1.632 / 23 | element 2, asphere |
| 4 | 42.36 | d4 | air | asphere |
| 5 | infinity | 0.6 | air | stop |
| 6 | 6.095 | 1.4 | 1.7725 / 49.6 | element 3, asphere |
| 7 | -150.295 | 0.1 | air | asphere |
| 8 | 7.871 | 1.5 | 1.83481 / 42.7 | element 4 |
| 9 | -13.316 | 0.9 | 1.74 / 28.3 | element 5 |
| 10 | 3.244 | d10 | air |  |
| 11 | 21 | 2 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -11.095 | d12 | air | asphere |
| 13 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 14 | infinity | 0.51 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -5.2269E-04 | -4.2503E-05 | 5.0832E-06 | -1.145E-07 |
| 4 | 0 | -7.9482E-04 | -2.7071E-05 | 4.9025E-06 | -1.3072E-07 |
| 6 | -1 | 3.4319E-05 | 2.8975E-05 | -3.0644E-06 | 0 |
| 7 | 0 | 8.7116E-05 | 2.8503E-05 | -4.2102E-06 | 0 |
| 11 | 0 | -8.4776E-04 | 3.4311E-05 | -4.0988E-07 | -5.3036E-09 |
| 12 | 0 | -7.177E-04 | 3.0467E-05 | -2.8829E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the diaphragm is 0.60 mm in front of the second lens group. It is surface
  5 here, so the surface numbers behind it are one higher than in the patent.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
