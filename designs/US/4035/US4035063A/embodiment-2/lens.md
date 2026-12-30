# Camera lens, 4 elements, 1 mm, f/4.5

- lens: US4035063A/embodiment-2
- source: US4035063A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact wide-angle photographic lens
system with a short overall length". It has 4 elements and one aspheric surface. The focal length is
1 mm at f/4.5, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.23868 | 0.1013 | 1.6223 / 53.2 | element 1 |
| 2 | -0.33877 | 0.0203 | 1.783 / 36.2 | element 2 |
| 3 | 0.44423 | 0.0949 | air |  |
| 4 | 5.81158 | 0.0492 | 1.66672 / 48.3 | element 3 |
| 5 | -0.40196 | 0.1016 | air |  |
| 6 | -0.17533 | 0.0463 | 1.62041 / 60.3 | element 4 |
| 7 | -0.41661 | 0.0145 | air |  |
| 8 | infinity | 0.0579 | 1.51633 / 64.2 | asphere |
| 9 | infinity | 0.444725 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -7.209E-02 | 4.5731E+01 | -3.8522E+02 | -6.1136E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.445 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 3 is printed as 0.4423, with one digit less than the
  other radii, and taken as 0.44423. With it the printed focal lengths of the lens (1) and of the
  first component (1.2841) and the printed back focus (0.445) follow.
