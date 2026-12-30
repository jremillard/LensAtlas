# Camera lens, 6 elements, 20.01 mm, f/2.43

- lens: US9086525B2/embodiment-5
- source: US9086525B2
- example: Embodiment 5, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 20.01
- f_number: 2.43
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera and personal digital
assistant". It has 6 elements and 2 aspheric surfaces. The focal length is 20.01 mm at f/2.43, with
a half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.041 | 1 | 1.68893 / 31.16 | element 1, asphere |
| 2 | 35.375 | 0.1 | air |  |
| 3 | 18.449 | 1.99 | 1.883 / 40.8 | element 2 |
| 4 | -21.673 | 0.8 | air |  |
| 5 | infinity | 6.17 | air | stop |
| 6 | -7.627 | 1.08 | 1.84666 / 23.78 | element 3 |
| 7 | -40.431 | 2.88 | 1.83481 / 42.72 | element 4 |
| 8 | -12.603 | 0.1 | air |  |
| 9 | 84.682 | 4.43 | 1.8061 / 40.73 | element 5 |
| 10 | -15.269 | 8.58 | air | asphere |
| 11 | -19.987 | 1.2 | 1.84666 / 23.78 | element 6 |
| 12 | -104.398 | 4.672 | air |  |
| 13 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.499676 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.73538E-05 | -3.07899E-07 | -1.81784E-09 | 6.98371E-11 |
| 10 | 0 | 5.50839E-05 | 8.64191E-08 | 3.64358E-10 | 6.27272E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 20.01 | mm | 0.08 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 10 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
