# Zoom lens, 8 elements, 31.31 to 147.28 mm, f/4.6 to 13.15

- lens: US6091901A/example-9
- source: US6091901A
- example: Example 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 31.31 to 147.28
- f_number: 4.6 to 13.15
- half_field_deg: 28.85 to 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Optical system and photographing apparatus
having image stabilizing function". It has 8 elements and 3 aspheric surfaces. The focal length is
31.31 to 147.28 mm at f/4.6 to 13.15, with a half field of 28.85 to 6.7 degrees. The table gives 2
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
| 1 | 31.31 | 4.6 | 28.85 | 1.75 | 2.62 | 16.08 | 5.990585 |
| 2 | 147.28 | 13.15 | 6.7 | 30.96 | 16.57 | 2 | 61.80599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 305.194 | 1.2 | 1.76503 / 29.2 | element 1 |
| 2 | 25.783 | 0.59 | air |  |
| 3 | 26.97 | 2.82 | 1.63935 / 58.1 | element 2 |
| 4 | -110.82 | d4 | air |  |
| 5 | -53 | 1 | 1.87482 / 41.3 | element 3 |
| 6 | 32.088 | 1.97 | 1.847 / 23.8 | element 4 |
| 7 | -224.126 | 0.2 | air |  |
| 8 | 19.294 | 2.1 | 1.70277 / 54.7 | element 5 |
| 9 | 308.623 | 0.55 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -131.454 | 1 | 1.84925 / 30.1 | element 6, asphere |
| 12 | 25.106 | 1.53 | air |  |
| 13 | 48.293 | 7 | 1.49202 / 69.8 | element 7 |
| 14 | -9.712 | d14 | air | asphere |
| 15 | -10.519 | 1.75 | 1.73257 / 51.3 | element 8, asphere |
| 16 | -68.36 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 107.49 | -1.5103E-04 | -2.2208E-06 | 5.6034E-08 | -2.0053E-09 |
| 14 | 0 | 2.0344E-05 | 2.7207E-08 | -3.6543E-09 | 2.6537E-11 |
| 15 | -0.64042 | 3.8297E-05 | 4.8352E-09 | 7.6473E-10 | -1.1378E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 31.31 | mm | 0.125 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 147.28 | mm | 0.589 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
