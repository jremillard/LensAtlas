# Camera lens, 4 elements, 1 mm, f/5.6

- lens: US7002757B2/embodiment-2
- source: US7002757B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 5.6
- half_field_deg: 25.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujinon Corporation from the patent "Single-focus lens for electronic still
cameras". It has 4 elements and 4 aspheric surfaces. The focal length is 1 mm at f/5.6, with a half
field of 25.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 25.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1724 | 0.2145 | 1.84666 / 23.8 | element 1 |
| 2 | 1.5727 | 0.2566 | air |  |
| 3 | -0.4309 | 0.2418 | 1.50848 / 56.4 | element 2, asphere |
| 4 | -0.5138 | 0.2756 | air | asphere |
| 5 | infinity | 0.1627 | air | stop |
| 6 | -1.9621 | 0.6759 | 1.62299 / 58.1 | element 3 |
| 7 | -0.6005 | 0.0286 | air |  |
| 8 | 0.5114 | 0.1716 | 1.50848 / 56.4 | element 4, asphere |
| 9 | 0.4588 | 0.589 | air | asphere |
| 10 | infinity | 0.186 | 1.5168 / 64.2 |  |
| 11 | infinity | -0.000783 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.2342 | 6.0209E+00 | -6.399E+00 | 3.1361E+01 | 3.7418E+02 |
| 4 | -1.5498 | 2.6051E+00 | 5.361E+00 | -1.5279E+02 | 4.3503E+02 |
| 8 | -3.914 | 3.1002E+00 | -1.9749E+01 | 2.2207E+01 | 7.9025E+01 |
| 9 | -3.0074 | 4.3944E+00 | -2.6639E+01 | 2.6483E+01 | 2.3546E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
