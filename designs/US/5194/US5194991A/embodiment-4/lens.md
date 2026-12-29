# Camera lens, 13 elements, 30.28 mm, f/4.65

- lens: US5194991A/embodiment-4
- source: US5194991A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.28
- f_number: 4.65
- half_field_deg: 35.55
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements
and 2 aspheric surfaces. The focal length is 30.28 mm at f/4.65, with a half field of 35.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 213.866 | 1.4 | 1.834 / 37.16 | element 1 |
| 2 | 23.802 | 0.644 | air |  |
| 3 | 24.368 | 4.925 | 1.603 / 65.48 | element 2 |
| 4 | 138.748 | 0.202 | air |  |
| 5 | 33.25 | 4.8 | 1.56013 / 46.99 | element 3 |
| 6 | -97.172 | 1.83 | air |  |
| 7 | -18.441 | 1.4 | 1.795 / 45.29 | element 4 |
| 8 | 29.933 | 0.55 | air |  |
| 9 | 27.842 | 2.5 | 1.80518 / 25.43 | element 5 |
| 10 | -74.08 | 0.497 | air |  |
| 11 | -71.028 | 1.4 | 1.6968 / 56.49 | element 6 |
| 12 | -75.082 | 1 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | -89.766 | 2.25 | 1.5927 / 35.29 | element 7, asphere |
| 15 | -18.567 | 0.2 | air |  |
| 16 | 48.14 | 2.5 | 1.71285 / 43.19 | element 8 |
| 17 | -28.862 | 0.883 | air |  |
| 18 | -12.9 | 1.25 | 1.74077 / 27.79 | element 9 |
| 19 | 30.695 | 0.354 | air |  |
| 20 | 34.411 | 3.25 | 1.603 / 65.48 | element 10 |
| 21 | -13.25 | 14.06 | air |  |
| 22 | -31.731 | 2.35 | 1.80518 / 25.43 | element 11 |
| 23 | -20.093 | 0.15 | air |  |
| 24 | -35.315 | 1.14 | 1.735 / 49.82 | element 12 |
| 25 | -40.911 | 4.06 | air |  |
| 26 | -15.179 | 1.1 | 1.72916 / 54.68 | element 13, asphere |
| 27 | 641.494 | 7.239652 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.0000041714 | 4.2167E-08 | 9.213E-10 | 1.7517E-11 |
| 26 | 0.0000083684 | 7.453E-08 | -4.143E-10 | 3.2416E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.28 | mm | 0.121 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 6, 21 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
