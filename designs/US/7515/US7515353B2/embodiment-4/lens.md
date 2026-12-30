# Zoom lens, 12 elements, 4.8 to 47.99 mm, f/1.85 to 2.38

- lens: US7515353B2/embodiment-4
- source: US7515353B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 47.99
- f_number: 1.85 to 2.38
- half_field_deg: 30.2 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including zoom
lens system". It has 12 elements and one aspheric surface. The focal length is 4.8 to 47.99 mm at
f/1.85 to 2.38, with a half field of 30.2 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 1.85 | 30.2 | 0.6 | 15.56 | 3.51 | 3.62 | 1.988239 |
| 2 | 11.25 | 2.03 | 13.15 | 7.99 | 8.17 | 1.76 | 5.38 | 1.980592 |
| 3 | 47.99 | 2.38 | 3.1 | 15.37 | 0.79 | 6.21 | 0.93 | 1.992886 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.565 | 1.1 | 1.84666 / 23.9 | element 1 |
| 2 | 20.908 | 4.4 | 1.60311 / 60.6 | element 2 |
| 3 | -172.605 | 0.18 | air |  |
| 4 | 18.059 | 2.65 | 1.7725 / 49.6 | element 3 |
| 5 | 50.525 | d5 | air |  |
| 6 | 25.959 | 0.6 | 2.095 / 29.4 | element 4 |
| 7 | 6.354 | 2.15 | air |  |
| 8 | -12.433 | 0.65 | 1.65844 / 50.9 | element 5 |
| 9 | 14.645 | 1 | air |  |
| 10 | 13.771 | 2.25 | 1.80518 / 25.4 | element 6 |
| 11 | -10.342 | 0.08 | air |  |
| 12 | -9.193 | 0.65 | 1.7725 / 49.6 | element 7 |
| 13 | -327.886 | d13 | air |  |
| 14 | 7.636 | 2.35 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -90.047 | 1.26 | air |  |
| 16 | infinity | 2.2 | air | stop |
| 17 | 44.405 | 0.65 | 1.84666 / 23.9 | element 9 |
| 18 | 6.208 | 0.6 | air |  |
| 19 | 18.775 | 1.3 | 1.60311 / 60.6 | element 10 |
| 20 | -39.915 | d20 | air |  |
| 21 | 9.078 | 2.7 | 1.72 / 50.2 | element 11 |
| 22 | -10.476 | 0.55 | 1.84666 / 23.9 | element 12 |
| 23 | -42.769 | d23 | air |  |
| 24 | infinity | 2.4 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -1.06835 | 5.1448E-05 | 3.21192E-07 | 4.22231E-09 | -2.91408E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 11.25 | mm | 0.045 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 47.99 | mm | 0.192 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The heading of the example prints 47.99 mm for the longest focal length, the table of the spaces
  49.99 mm. The lens gives 47.97 mm.
