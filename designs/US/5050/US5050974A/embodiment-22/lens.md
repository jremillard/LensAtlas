# Endoscope objective, 7 elements, 1 mm, f/3.826

- lens: US5050974A/embodiment-22
- source: US5050974A
- example: Embodiment 22 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.826
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 3 aspheric surfaces. The focal length is 1 mm at f/3.826, with a half field of
60 degrees.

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
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.3216 | 0.3322 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.5839 | 0.2458 | air |  |
| 3 | 3.2317 | 0.3522 | 1.84666 / 23.78 | element 2 |
| 4 | -1.347 | 0.0664 | air |  |
| 5 | infinity | 0.0664 | air | stop |
| 6 | -1.2449 | 0.1993 | 1.80518 / 25.43 | element 3 |
| 7 | 1.6804 | 0.6977 | 1.51633 / 64.15 | element 4 |
| 8 | -0.7957 | 0.0664 | air |  |
| 9 | 7.0988 | 0.1728 | 1.84666 / 23.78 | element 5 |
| 10 | 1.7664 | 0.897 | 1.51633 / 64.15 | element 6 |
| 11 | -1.6196 | 0.1395 | air |  |
| 12 | infinity | 0.2658 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4651 | 1.52 / 74 |  |
| 14 | infinity | 0.2658 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.2543 | air |  |
| 16 | 2.5285 | 0.6264 | 1.51633 / 64.15 | element 7, asphere |
| 17 | -54.0626 | 0.2414 | air | asphere |
| 18 | infinity | 1.2425 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2658 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.1397073 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 3.302E-02 | -7.8286E-03 |
| 16 | 0 | -1.4437E-02 | -2.4025E-03 |
| 17 | 0 | 9.9295E-04 | -8.4124E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 22 in text.md |
| ih | image height of the chief ray, magnitude | 60 deg | 1.0963 | mm | 0.0219 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
