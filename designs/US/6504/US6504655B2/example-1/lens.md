# Wide converter, 15 elements, 3.955 mm, f/2.39

- lens: US6504655B2/example-1
- source: US6504655B2
- example: Example 1 (table 1, with the master lens of table 3) in text.md
- type: wide converter
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.955
- f_number: 2.39
- half_field_deg: 43.15
- wavelength_um: 0.5876
- reading: AI

## Description

A wide converter by Nikon Corporation from the patent "Wide converter lens". It has 15 elements and
1 aspheric surface. The focal length is 3.955 mm at f/2.39, with a half field of 43.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.9346 | 4 | 1.5168 / 64.1 | element 1 |
| 2 | -669.422 | 0.2 | air |  |
| 3 | 80.7468 | 2 | 1.883 / 40.77 | element 2 |
| 4 | 20.7015 | 18 | air |  |
| 5 | 72.918 | 3.3 | 1.80518 / 25.43 | element 3 |
| 6 | -112.1078 | 0.6 | air |  |
| 7 | infinity | 1 | 1.5168 / 64.1 | element 4 |
| 8 | infinity | 4.204 | air |  |
| 9 | 22.2121 | 1.1 | 1.8061 / 33.27 | element 5 |
| 10 | 8.6992 | 2.85 | air |  |
| 11 | -40.9154 | 1 | 1.5168 / 64.2 | element 6 |
| 12 | 8.3011 | 3 | 1.84666 / 23.78 | element 7 |
| 13 | 20.0294 | 19.833 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 32.0291 | 1.8 | 1.8061 / 33.27 | element 8 |
| 16 | -179.4433 | 0.1 | air |  |
| 17 | 9.4557 | 5 | 1.67003 / 47.19 | element 9 |
| 18 | -12.702 | 3.95 | 1.84666 / 23.78 | element 10 |
| 19 | 7.7984 | 1.2 | air |  |
| 20 | -1708.3816 | 1.75 | 1.80518 / 25.46 | element 11 |
| 21 | -31.0757 | 0.8 | air |  |
| 22 | 12.0582 | 2.3 | 1.835 / 42.97 | element 12 |
| 23 | 63.5771 | 3 | air |  |
| 24 | 111.2911 | 1.9 | 1.66547 / 55.18 | element 13 |
| 25 | -22.0165 | 1 | air | asphere |
| 26 | infinity | 2.9 | 1.5168 / 64.1 | element 14 |
| 27 | infinity | 1.6 | air |  |
| 28 | infinity | 0.8 | 1.5168 / 64.1 | element 15 |
| 29 | infinity | 1.214583 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | 2.9906E-04 | -3.2206E-06 | 2.7902E-07 | -7.9353E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.955 | mm | 0.0158 | printed | Example 1 (table 1, with the master lens of table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 to 6 are the wide converter. The surfaces behind it are the master lens of table 3
  (folder table-3), at the printed distance of 0.6.
- The patent prints the magnification 0.667 of the converter and the focal length 5.93 of the master
  lens. Their product is the expected focal length here.
- Surface 25: the patent prints K = 1 in a formula with 1 - K y²/r², which is a sphere with added
  terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
