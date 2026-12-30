# Endoscope objective, 7 elements, 1 mm, f/3.821

- lens: US5050974A/embodiment-19
- source: US5050974A
- example: Embodiment 19 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.821
- half_field_deg: 59.989
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.821, with a half field of
59.989 degrees.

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
- Half field: 59.989 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.7641 | 0.3318 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.5903 | 0.2455 | air |  |
| 3 | 3.2669 | 0.3517 | 1.84666 / 23.78 | element 2 |
| 4 | -1.3331 | 0.0664 | air |  |
| 5 | infinity | 0.0664 | air | stop |
| 6 | -1.2398 | 0.1991 | 1.80518 / 25.43 | element 3 |
| 7 | 1.7384 | 0.6967 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8023 | 0.0664 | air |  |
| 9 | 7.1278 | 0.1725 | 1.84666 / 23.78 | element 5 |
| 10 | 1.7921 | 0.8958 | 1.51633 / 64.15 | element 6 |
| 11 | -1.6209 | 0.1393 | air |  |
| 12 | infinity | 0.2654 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4645 | 1.52 / 74 |  |
| 14 | infinity | 0.2654 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.2554 | air |  |
| 16 | 2.5348 | 0.6172 | 1.51633 / 64.15 | element 7, asphere |
| 17 | -35.561 | 0.2346 | air |  |
| 18 | infinity | 1.2409 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2654 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.1387154 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.7612E-02 | -2.9431E-03 |
| 16 | 0 | -1.399E-02 | -3.7958E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 19 in text.md |
| ih | image height of the chief ray, magnitude | 59.989 deg | 1.0949 | mm | 0.0219 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
