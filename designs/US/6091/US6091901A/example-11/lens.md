# Zoom lens, 8 elements, 31.31 to 147.46 mm, f/4.6 to 13.15

- lens: US6091901A/example-11
- source: US6091901A
- example: Example 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.31 to 147.46
- f_number: 4.6 to 13.15
- half_field_deg: 28.85 to 6.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.31 to 147.46 mm at f/4.6 to 13.15, with a half field of 28.85 to 6.65 degrees. The table gives 2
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
| 1 | 31.31 | 4.6 | 28.85 | 1.75 | 2.64 | 16.28 | 5.993577 |
| 2 | 147.46 | 13.15 | 6.65 | 31.02 | 16.43 | 2.49 | 65.19074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 391.436 | 1.2 | 1.77122 / 28.1 | element 1 |
| 2 | 30.31 | 0.58 | air |  |
| 3 | 31.878 | 2.69 | 1.60945 / 59.7 | element 2 |
| 4 | -92.398 | d4 | air |  |
| 5 | -73.239 | 1 | 1.8664 / 41.7 | element 3 |
| 6 | 34.478 | 1.92 | 1.847 / 23.8 | element 4 |
| 7 | -2091.672 | 0.2 | air |  |
| 8 | 18.191 | 1.98 | 1.75212 / 46.6 | element 5 |
| 9 | 71.771 | 0.69 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -168.167 | 1 | 1.8205 / 31.2 | element 6, asphere |
| 12 | 20.635 | 0.95 | air |  |
| 13 | 34.845 | 7.76 | 1.49083 / 69.9 | element 7 |
| 14 | -9.413 | d14 | air | asphere |
| 15 | -11.047 | 1.75 | 1.70604 / 54.3 | element 8, asphere |
| 16 | -92.391 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 425.74 | -1.6791E-04 | -2.1453E-06 | 3.9244E-08 | -2.129E-09 |
| 14 | 0 | 1.6394E-05 | -7.0685E-08 | -1.7003E-10 | -6.6592E-11 |
| 15 | -0.64311 | 3.5297E-05 | 4.1903E-08 | 9.7848E-10 | -1.2938E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.31 | mm | 0.125 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 147.46 | mm | 0.59 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
