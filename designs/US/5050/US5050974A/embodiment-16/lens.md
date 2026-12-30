# Endoscope objective, 7 elements, 1 mm, f/3.723

- lens: US5050974A/embodiment-16
- source: US5050974A
- example: Embodiment 16 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.723
- half_field_deg: 66.792
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 1 aspheric surface. The focal length is 1 mm at f/3.723, with a half field of
66.792 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.792 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3189 | 1.883 / 40.78 | element 1 |
| 2 | 0.6107 | 0.236 | air |  |
| 3 | 3.6012 | 0.338 | 1.84666 / 23.78 | element 2 |
| 4 | -1.1958 | 0.0638 | air |  |
| 5 | infinity | 0.0638 | air | stop |
| 6 | -1.2107 | 0.1913 | 1.80518 / 25.43 | element 3 |
| 7 | 2.0604 | 0.6696 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8796 | 0.0638 | air |  |
| 9 | 6.1125 | 0.1658 | 1.84666 / 23.78 | element 5 |
| 10 | 2.0098 | 0.861 | 1.51633 / 64.15 | element 6 |
| 11 | -1.6842 | 0.1339 | air |  |
| 12 | infinity | 0.2551 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4464 | 1.52 / 74 |  |
| 14 | infinity | 0.2551 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.2572 | air |  |
| 16 | 2.4259 | 0.7334 | 1.51633 / 64.15 | element 7 |
| 17 | -28.7961 | 0.3079 | air | asphere |
| 18 | infinity | 1.1926 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2551 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.1476284 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 17 | 0 | 1.2395E-02 | 5.8165E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 16 in text.md |
| ih | image height of the chief ray, magnitude | 66.792 deg | 1.0523 | mm | 0.021 | printed | Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
