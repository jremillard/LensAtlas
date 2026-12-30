# Miniature camera lens, 4 elements, 4.608 mm, f/2.8

- lens: US7817356B2/embodiment-1
- source: US7817356B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.608
- f_number: 2.8
- half_field_deg: 31.25
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SEIKO Precision Inc. from the patent "Imaging lens, and imaging apparatus
and mobile terminal apparatus using the same". It has 4 elements and 8 aspheric surfaces. The focal
length is 4.608 mm at f/2.8, with a half field of 31.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.488 | 0.925 | 1.53116 / 56 | element 1, asphere |
| 3 | -3.037 | 0.1 | air | asphere |
| 4 | -28.484 | 0.4 | 1.58547 / 30 | element 2, asphere |
| 5 | 2.099 | 0.868 | air | asphere |
| 6 | -6.334 | 1.137 | 1.53116 / 56 | element 3, asphere |
| 7 | -1.31 | 0.15 | air | asphere |
| 8 | 2.066 | 0.464 | 1.53116 / 30 | element 4, asphere |
| 9 | 0.872 | 0.65 | air | asphere |
| 10 | infinity | 0.35 | 1.5168 / 64 |  |
| 11 | infinity | 0.855 | air |  |
| 12 | infinity | -0.000016 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.769373396 | -2.536898E-03 | -1.2261241E-02 | -2.6981607E-02 | 2.4703563E-02 | -2.4502512E-02 |
| 3 | 3.178393447 | -2.1123253E-02 | -3.0578332E-02 | 1.1072979E-02 | -1.709723E-03 | -3.90471E-03 |
| 4 | 0 | -9.8939915E-02 | 8.910474E-03 | 1.6588865E-02 | -4.314961E-03 | 3.368669E-03 |
| 5 | -3.875315916 | -2.1697245E-02 | 2.4025657E-02 | -7.59005E-04 | 1.669814E-03 | 9.60425E-04 |
| 6 | 0 | 2.3235673E-02 | -2.456513E-02 | 4.566098E-03 | 2.261709E-03 | -1.086173E-03 |
| 7 | -0.544180791 | 1.21669299E-01 | -5.4622542E-02 | 1.6503186E-02 | -1.067954E-03 | -1.17652E-04 |
| 8 | -18.15615641 | -7.0711947E-02 | -1.487229E-03 | 3.67362E-03 | -1.54773E-04 | -9.29292E-05 |
| 9 | -3.935881495 | -7.6327375E-02 | 2.0484091E-02 | -4.670838E-03 | 6.27873E-04 | -3.94422E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.608 | mm | 0.0184 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
