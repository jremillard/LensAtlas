# Zoom lens, 7 elements, 38.987 mm, f/5.57

- lens: US6710935B2/example-4
- source: US6710935B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38.987
- f_number: 5.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom optical system and camera using the same".
It has 7 elements and 4 aspheric surfaces. The focal length is 38.987 mm at f/5.57.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.4 | 1 | 1.84666 / 23.78 | element 1 |
| 2 | -54.607 | 0.2 | air |  |
| 3 | 17.635 | 2.97 | 1.497 / 81.54 | element 2 |
| 4 | -159.899 | 2.5 | air |  |
| 5 | -15.76 | 1 | 1.788 / 47.37 | element 3 |
| 6 | 26.866 | 0.21 | air |  |
| 7 | 12.999 | 2.5 | 1.56732 / 42.82 | element 4 |
| 8 | 217.826 | 1 | air |  |
| 9 | 30.227 | 2.57 | 1.58313 / 59.38 | element 5, asphere |
| 10 | -15.201 | 0.8 | air | asphere |
| 11 | infinity | 11.06 | air | stop |
| 12 | -27.082 | 2.5 | 1.58423 / 30.49 | element 6, asphere |
| 13 | -24.253 | 2.94 | air | asphere |
| 14 | -9.325 | 1.5 | 1.72916 / 54.68 | element 7 |
| 15 | -45.282 | 10.014395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 9 | 0 | 8.2881E-06 | 2.05525E-08 | 2.70369E-07 | -2.65756E-09 | -1.23506E-10 |
| 10 | 0 | 1.84138E-04 | 3.28778E-06 | -1.33644E-07 | 2.42402E-08 | -8.59865E-10 |
| 12 | 0 | 9.14163E-05 | -6.83379E-06 | 4.04293E-07 | -9.35746E-09 | 8.41597E-11 |
| 13 | 0 | -4.8554E-05 | -3.46263E-06 | 1.54908E-07 | -3.02491E-09 | 2.29389E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38.987 | mm | 0.156 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 1, 4, 11 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
