# Zoom lens, 8 elements, 31.31 to 151.26 mm, f/4.6 to 13.15

- lens: US6091901A/example-12
- source: US6091901A
- example: Example 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.31 to 151.26
- f_number: 4.6 to 13.15
- half_field_deg: 28.85 to 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.31 to 151.26 mm at f/4.6 to 13.15, with a half field of 28.85 to 6.5 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 31.31 | 4.6 | 28.85 | 2.21 | 3 | 16.44 | 5.989858 |
| 2 | 151.26 | 13.15 | 6.5 | 29.35 | 14.64 | 2 | 70.084842 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -566.609 | 1.2 | 1.66472 / 31.5 | element 1 |
| 2 | 20.313 | 0.61 | air |  |
| 3 | 21.227 | 3.23 | 1.68406 / 56 | element 2 |
| 4 | -141.452 | d4 | air |  |
| 5 | -86.672 | 1 | 1.881 / 41 | element 3 |
| 6 | 28.324 | 1.89 | 1.847 / 23.8 | element 4 |
| 7 | 409.33 | 0.54 | air |  |
| 8 | 18.381 | 2.12 | 1.63023 / 40.9 | element 5 |
| 9 | 351.36 | 0.54 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -41.212 | 1 | 1.85364 / 26 | element 6, asphere |
| 12 | 49.825 | 2.3 | air |  |
| 13 | 60.232 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -9.834 | d14 | air | asphere |
| 15 | -14.06 | 1.75 | 1.64355 / 57.9 | element 8 |
| 16 | 88.878 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 10.529 | -1.287E-04 | -1.7078E-06 | 6.0283E-08 | -2.0709E-09 |
| 14 | 0 | 4.087E-05 | 9.8153E-08 | -3.2579E-09 | 1.0826E-10 |
| 16 | 0 | -5.5657E-05 | 1.6241E-07 | -5.658E-10 | 6.0893E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.31 | mm | 0.125 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 151.26 | mm | 0.605 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
