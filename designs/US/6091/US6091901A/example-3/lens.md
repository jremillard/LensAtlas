# Zoom lens, 8 elements, 27.19 to 128.06 mm, f/4.6 to 13.15

- lens: US6091901A/example-3
- source: US6091901A
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.19 to 128.06
- f_number: 4.6 to 13.15
- half_field_deg: 32.4 to 7.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
27.19 to 128.06 mm at f/4.6 to 13.15, with a half field of 32.4 to 7.65 degrees. The table gives 2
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
| 1 | 27.19 | 4.6 | 32.4 | 1.75 | 3 | 12.74 | 6.001427 |
| 2 | 128.06 | 13.15 | 7.65 | 22.36 | 11.67 | 2 | 64.065736 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.142 | 1.2 | 1.66734 / 31.4 | element 1 |
| 2 | 17.736 | 0.65 | air |  |
| 3 | 18.692 | 4.56 | 1.67423 / 56.4 | element 2 |
| 4 | -79.859 | d4 | air |  |
| 5 | -107.326 | 1 | 1.881 / 41 | element 3 |
| 6 | 24.105 | 1.83 | 1.847 / 23.8 | element 4 |
| 7 | 195.594 | 2.49 | air |  |
| 8 | 14.739 | 2.12 | 1.59792 / 38 | element 5 |
| 9 | 143.109 | 0.58 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -29.165 | 1 | 1.8488 / 24.4 | element 6, asphere |
| 12 | 72.022 | 1.61 | air |  |
| 13 | 44.741 | 5 | 1.487 / 70.4 | element 7 |
| 14 | -8.703 | d14 | air | asphere |
| 15 | -12.169 | 1.75 | 1.697 / 55.5 | element 8 |
| 16 | 90.625 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 12.566 | -1.3859E-04 | -2.1713E-06 | 1.0259E-07 | -3.8278E-09 |
| 14 | 0 | 8.9051E-05 | 6.1426E-07 | -1.2156E-08 | 4.6838E-10 |
| 16 | 0 | -8.6357E-05 | 3.0732E-07 | -9.9206E-10 | 1.0478E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.19 | mm | 0.109 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 128.06 | mm | 0.512 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
