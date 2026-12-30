# Endoscope objective, 8 elements, 1 mm, f/3.635

- lens: US5050974A/embodiment-21
- source: US5050974A
- example: Embodiment 21 in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.635
- half_field_deg: 56.801
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 8 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.635, with a half field of
56.801 degrees.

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
- Half field: 56.801 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3277 | 1.8061 / 40.95 | element 1, asphere |
| 2 | 0.5828 | 0.7138 | air |  |
| 3 | -3.7267 | 0.3642 | 1.84666 / 23.78 | element 2 |
| 4 | -1.2734 | 0.0364 | air |  |
| 5 | infinity | 0.1092 | air | stop |
| 6 | -1.8059 | 0.1821 | 1.84666 / 23.78 | element 3 |
| 7 | 1.557 | 0.6336 | 1.51633 / 64.15 | element 4 |
| 8 | -1.2178 | 0.0728 | air |  |
| 9 | 6.2187 | 0.5462 | 1.6968 / 55.52 | element 5 |
| 10 | -1.8999 | 0.0728 | air |  |
| 11 | infinity | 1.0925 | 1.52 / 74 |  |
| 12 | infinity | 0.2986 | air |  |
| 13 | -2.2076 | 0.2185 | 1.84666 / 23.78 | element 6 |
| 14 | 43.3086 | 0.4224 | 1.51633 / 64.15 | element 7 |
| 15 | -2.5432 | 0.3038 | air |  |
| 16 | 2.3477 | 0.6191 | 1.7725 / 49.66 | element 8, asphere |
| 17 | infinity | 1.0925 | 1.54814 / 45.78 |  |
| 18 | infinity | 0.2913 | 1.51633 / 64.15 |  |
| 19 | infinity | -0.08551096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 2.3517E-01 | 1.999E-01 | -1.6297E-01 | 4.3056E-02 |
| 16 | -5.301 | 0 | -1.2093E-02 | 6.6784E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 21 in text.md |
| ih | image height of the chief ray, magnitude | 56.801 deg | 1.2017 | mm | 0.024 | printed | Embodiment 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
