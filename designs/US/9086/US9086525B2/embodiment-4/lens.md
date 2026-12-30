# Camera lens, 6 elements, 26.1 mm, f/2.55

- lens: US9086525B2/embodiment-4
- source: US9086525B2
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.1
- f_number: 2.55
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera and personal digital
assistant". It has 6 elements and 2 aspheric surfaces. The focal length is 26.1 mm at f/2.55, with a
half field of 28.4 degrees.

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
- Half field: 28.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.106 | 1 | 1.68893 / 31.16 | element 1, asphere |
| 2 | 38.954 | 0.1 | air |  |
| 3 | 19.4 | 2.49 | 1.883 / 40.8 | element 2 |
| 4 | -25.409 | 0.8 | air |  |
| 5 | infinity | 4.02 | air | stop |
| 6 | -10.106 | 0.8 | 1.69895 / 30.05 | element 3 |
| 7 | 40.833 | 3.15 | 1.83481 / 42.72 | element 4 |
| 8 | -14.427 | 0.1 | air |  |
| 9 | -30.482 | 2 | 1.7433 / 49.33 | element 5 |
| 10 | -18.907 | 14.76 | air | asphere |
| 11 | -13.992 | 1.2 | 1.58144 / 40.89 | element 6 |
| 12 | -24.992 | 4.603 | air |  |
| 13 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.499576 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.18356E-05 | -7.05306E-08 | 0 | 0 |
| 10 | 0 | 3.82341E-05 | 2.118E-07 | -1.03464E-09 | 3.68428E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.1 | mm | 0.104 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
