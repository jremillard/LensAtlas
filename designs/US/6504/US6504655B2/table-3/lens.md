# Camera lens, 9 elements, 5.93 mm, f/2.39

- lens: US6504655B2/table-3
- source: US6504655B2
- example: Table 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.93
- f_number: 2.39
- half_field_deg: 32.15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Wide converter lens". It has 9 elements and one
aspheric surface. The focal length is 5.93 mm at f/2.39, with a half field of 32.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.5168 / 64.1 |  |
| 2 | infinity | 4.204 | air |  |
| 3 | 22.2121 | 1.1 | 1.8061 / 33.27 | element 1 |
| 4 | 8.6992 | 2.85 | air |  |
| 5 | -40.9154 | 1 | 1.5168 / 64.2 | element 2 |
| 6 | 8.3011 | 3 | 1.84666 / 23.78 | element 3 |
| 7 | 20.0294 | 19.833 | air |  |
| 8 | infinity | 1 | air | stop |
| 9 | 32.0291 | 1.8 | 1.8061 / 33.27 | element 4 |
| 10 | -179.4433 | 0.1 | air |  |
| 11 | 9.4557 | 5 | 1.67003 / 47.19 | element 5 |
| 12 | -12.702 | 3.95 | 1.84666 / 23.78 | element 6 |
| 13 | 7.7984 | 1.2 | air |  |
| 14 | -1708.3816 | 1.75 | 1.80518 / 25.46 | element 7 |
| 15 | -31.0757 | 0.8 | air |  |
| 16 | 12.0582 | 2.3 | 1.835 / 42.97 | element 8 |
| 17 | 63.5771 | 3 | air |  |
| 18 | 111.2911 | 1.9 | 1.66547 / 55.18 | element 9 |
| 19 | -22.0165 | 1 | air | asphere |
| 20 | infinity | 2.9 | 1.5168 / 64.1 |  |
| 21 | infinity | 1.6 | air |  |
| 22 | infinity | 0.8 | 1.5168 / 64.1 |  |
| 23 | infinity | 1.203484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | 0 | 2.9906E-04 | -3.2206E-06 | 2.7902E-07 | -7.9353E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.93 | mm | 0.0237 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- This is the camera ("master lens B") for which the wide converters of the patent are made. The
  patent prints K = 1 in a formula with 1 - K y²/r², which is a sphere with added terms.
