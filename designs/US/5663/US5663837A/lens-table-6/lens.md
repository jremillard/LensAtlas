# Camera lens, 5 elements, 39 mm, f/4.1

- lens: US5663837A/lens-table-6
- source: US5663837A
- example: Lens table 6, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4.1
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 mm at f/4.1, with a half field of 28.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1301.444 | 1.5 | 1.6727 / 32.2 | element 1 |
| 2 | 41.2 | 0.3 | air |  |
| 3 | 20.74 | 3.1 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 16.753 | 2.5 | air | asphere |
| 5 | 56.506 | 3.4 | 1.5186 / 70 | element 3 |
| 6 | -11.147 | 2.2 | air |  |
| 7 | infinity | 11.27 | air | stop |
| 8 | -35.824 | 3 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -21.25 | 4.5 | air |  |
| 10 | -10.894 | 1.5 | 1.717 / 48 | element 5 |
| 11 | -46.601 | 11.704257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5966 | -2.903E-04 | -4.319E-06 | 1.737E-08 | -3.966E-10 |
| 4 | -0.7843 | -1.521E-04 | -3.218E-06 | 4.413E-08 | -9.04E-11 |
| 8 | -0.7009 | 4.787E-05 | 1.128E-07 | 4.851E-09 | -2.668E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
