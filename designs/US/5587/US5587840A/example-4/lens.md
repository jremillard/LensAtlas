# Zoom lens, 5 elements, 29 to 101.45 mm, f/5.7 to 9.7

- lens: US5587840A/example-4
- source: US5587840A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 101.45
- f_number: 5.7 to 9.7
- half_field_deg: 36.75 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 5 elements and 3 aspheric
surfaces. The focal length is 29 to 101.45 mm at f/5.7 to 9.7, with a half field of 36.75 to 12.05
degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d9 | d11 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 5.7 | 36.75 | 0.5 | 3.35 | 12.62 | 5.867111 |
| 2 | not given | not given | not given | 9.16 | 11.63 | 5.52 | 26.642262 |
| 3 | 101.45 | 9.7 | 12.05 | 13.59 | 15.31 | 2 | 58.238661 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.019 | 1.2 | 1.846659 / 23.8 | element 1 |
| 2 | 39.364 | d2 | air | asphere |
| 3 | 13.224 | 3.04 | 1.48749 / 70.2 | element 2 |
| 4 | 36.24 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -7.664 | 1.65 | 1.882997 / 40.8 | element 3 |
| 7 | -9.145 | 1.38 | air |  |
| 8 | 33.352 | 5 | 1.48749 / 70.2 | element 4 |
| 9 | -14.929 | d9 | air | asphere |
| 10 | -11.5 | 1.5 | 1.743198 / 49.3 | element 5, asphere |
| 11 | -115.205 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.85137E-06 | 3.98469E-08 | -3.4623E-10 | 1.62102E-12 |
| 9 | -2.9514 | -9.54658E-06 | -5.92173E-07 | 2.16526E-08 | -2.34397E-10 |
| 10 | -0.863229 | 5.8248E-05 | -2.31662E-07 | 2.84595E-10 | -4.12094E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 101.45 | mm | 0.406 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
