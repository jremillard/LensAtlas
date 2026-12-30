# Telephoto lens, 5 elements, 1 mm, f/5.3

- lens: US5270825A/embodiment-1
- source: US5270825A
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.3
- half_field_deg: 6.483
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Olympus Optical Co., Ltd. from the patent "Imaging optical system having a moire
elimination effect". It has 5 elements and 1 aspheric surface. The focal length is 1 mm at f/5.3,
with a half field of 6.483 degrees.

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
- Half field: 6.483 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0101 | air | stop |
| 2 | infinity | 0.0338 | 1.51633 / 64.15 |  |
| 3 | infinity | 0.1387 | air |  |
| 4 | infinity | 0.0274 | 1.51633 / 64.15 |  |
| 5 | infinity | 0.0947 | air |  |
| 6 | -0.516 | 0.0338 | 1.65160 / 58.52 | element 1, asphere |
| 7 | 0.2372 | 0.0609 | 1.71736 / 29.51 | element 2 |
| 8 | 0.4516 | 0.1827 | air |  |
| 9 | 1.7262 | 0.1218 | 1.73400 / 51.49 | element 3 |
| 10 | -0.5382 | 0.0169 | air |  |
| 11 | -51.7006 | 0.1691 | 1.74400 / 44.73 | element 4 |
| 12 | -0.297 | 0.044 | 1.78472 / 25.71 | element 5 |
| 13 | -1.4354 | 0.0271 | air |  |
| 14 | infinity | 0.0605 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.534758 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 |
|---|---|---|---|---|
| 6 | 0 | 1.0209E-01 | 2.9207E+00 | -1.8885E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The printed conical coefficient P is 1 + K, so K is 0. The terms B, E, F are those of r², r⁴, r⁶.
  With the term of r² the table gives the printed focal length of 1.
