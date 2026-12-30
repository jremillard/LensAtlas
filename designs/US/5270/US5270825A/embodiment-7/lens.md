# Telephoto lens, 11 elements, 18.285 to 28.252 mm, f/3.457 to 5.125

- lens: US5270825A/embodiment-7
- source: US5270825A
- example: Embodiment 7, in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 18.285 to 28.252
- f_number: 3.457 to 5.125
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system having a moire
elimination effect". It has 11 elements and 1 aspheric surface. The focal length is 18.285 to 28.252
mm at f/3.457 to 5.125. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d22 |
|---|---|---|---|---|---|---|
| 1 | 18.285 | 3.457 | not given | 1 | 3.34 | 4.872292 |
| 2 | 28.252 | 5.125 | not given | 3.54 | 0.8 | 5.767196 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 |  |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 |  |
| 5 | infinity | 3.2 | air |  |
| 6 | infinity | 9 | 1.79952 / 42.24 |  |
| 7 | infinity | 1.1 | air |  |
| 8 | 9.031 | 3.07 | 1.51633 / 64.15 | element 1, asphere |
| 9 | 25.335 | d9 | air |  |
| 10 | infinity | 7.46 | 1.54869 / 45.55 |  |
| 11 | infinity | 1.2 | air |  |
| 12 | -8.619 | 0.8 | 1.88300 / 40.78 | element 2 |
| 13 | 16.984 | d13 | air |  |
| 14 | infinity | 3 | 1.69680 / 55.52 | element 3 |
| 15 | -10.101 | 0.2 | air |  |
| 16 | 30.5 | 2.5 | 1.51633 / 64.15 | element 4 |
| 17 | -267.886 | 0.2 | air |  |
| 18 | 9.835 | 4 | 1.69680 / 55.52 | element 5 |
| 19 | infinity | 0.97 | 1.84666 / 23.78 | element 6 |
| 20 | 17.401 | 2.2 | air |  |
| 21 | infinity | 6.5 | 1.54869 / 45.55 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 8 | -0.0167 | 2.3958E-03 | -2.8856E-03 | 1.3786E-03 | -3.3695E-04 | 4.4546E-05 | -3.0277E-06 | 8.2796E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.285 | mm | 0.0731 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 28.252 | mm | 0.113 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P = 0.9833 is 1 + K, so K is -0.0167. The terms E to K are those
  of r⁴ to r¹⁶.
