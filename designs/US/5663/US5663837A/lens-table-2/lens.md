# Camera lens, 5 elements, 39 mm, f/4

- lens: US5663837A/lens-table-2
- source: US5663837A
- example: Lens table 2, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39
- f_number: 4
- half_field_deg: 28.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Lens system". It has 5 elements and 3 aspheric
surfaces. The focal length is 39 mm at f/4, with a half field of 28.5 degrees.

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
- Half field: 28.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.802 | 2.5 | 1.58518 / 30.2 | element 1, asphere |
| 2 | 14.513 | 1.2 | air | asphere |
| 3 | -114.534 | 1.8 | 1.74 / 28.2 | element 2 |
| 4 | 60.723 | 1.8 | air |  |
| 5 | 43.568 | 4 | 1.5168 / 64.1 | element 3 |
| 6 | -11.897 | 1.4 | air |  |
| 7 | infinity | 14.6 | air | stop |
| 8 | -28.587 | 2.5 | 1.58518 / 30.2 | element 4, asphere |
| 9 | -18.823 | 4.2 | air |  |
| 10 | -10.859 | 1.5 | 1.77279 / 49.5 | element 5 |
| 11 | -35.639 | 9.33761 | air | to the image |

Materials are index / Abbe number.

| surface | K | A6 | A8 | A10 |
|---|---|---|---|---|
| 1 | -4.758 | -3.302E-06 | -2.866E-09 | -1.307E-10 |
| 2 | -0.5681 | -1.997E-06 | -1.194E-08 | 8.592E-11 |
| 8 | -8.425 | 6.561E-07 | -1.741E-09 | 1.857E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39 | mm | 0.156 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
