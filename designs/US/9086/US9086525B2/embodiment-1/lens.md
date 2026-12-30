# Camera lens, 6 elements, 22.99 mm, f/2.55

- lens: US9086525B2/embodiment-1
- source: US9086525B2
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.99
- f_number: 2.55
- half_field_deg: 32.4
- magnification: -0.05
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera and personal digital
assistant". It has 6 elements and 2 aspheric surfaces. The focal length is 22.99 mm at f/2.55, with
a half field of 32.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 477.486 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.075 | 1 | 1.68893 / 31.08 | element 1, asphere |
| 2 | 47.506 | 0.1 | air |  |
| 3 | 18.926 | 2.16 | 1.883 / 40.76 | element 2 |
| 4 | -23.061 | 0.8 | air |  |
| 5 | infinity | 4.79 | air | stop |
| 6 | -8.544 | 0.82 | 1.69895 / 30.13 | element 3 |
| 7 | 28.214 | 2.56 | 1.83481 / 42.71 | element 4 |
| 8 | -20.938 | 0.1 | air |  |
| 9 | -138.07 | 2.76 | 1.7432 / 49.29 | element 5 |
| 10 | -12.915 | 8.72 | air | asphere |
| 11 | -11.296 | 1.2 | 1.51742 / 52.43 | element 6 |
| 12 | -22.532 | 7.379 | air |  |
| 13 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 1.64917 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.83484E-05 | -2.17156E-07 | 5.68288E-09 | -1.59389E-10 |
| 10 | 0 | 5.68159E-05 | 2.68561E-07 | -3.11147E-10 | 2.28609E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.99 | mm | 0.092 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.05, like the distance of the image.
- The space after surface 12 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
