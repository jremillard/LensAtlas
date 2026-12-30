# Camera lens, 6 elements, 22.99 mm, f/2.55

- lens: US8599500B2/embodiment-3
- source: US8599500B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.99
- f_number: 2.55
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging lens, camera and personal digital
assistant". It has 6 elements and one aspheric surface. The focal length is 22.99 mm at f/2.55, with
a half field of 32.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.416 | 1 | 1.54814 / 45.78 | element 1 |
| 2 | 128.083 | 0.1 | air |  |
| 3 | 23.801 | 1.74 | 1.883 / 40.76 | element 2 |
| 4 | -44.679 | 0.8 | air |  |
| 5 | infinity | 3.81 | air | stop |
| 6 | -9.949 | 0.8 | 1.80518 / 25.42 | element 3 |
| 7 | 26.658 | 2.78 | 1.883 / 40.76 | element 4 |
| 8 | -24.229 | 0.1 | air |  |
| 9 | 270.532 | 3.23 | 1.854 / 40.39 | element 5 |
| 10 | -15.271 | 10.99 | air | asphere |
| 11 | -11.494 | 1.2 | 1.48749 / 70.24 | element 6 |
| 12 | -24.356 | 6.474 | air |  |
| 13 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.499613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 4.68271E-05 | -7.49722E-08 | 3.11817E-09 | -1.79903E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.99 | mm | 0.092 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
