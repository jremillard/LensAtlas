# Zoom lens, 7 elements, 5.97 to 23.8 mm, f/2.87 to 5.86

- lens: US7227696B1/example-2
- source: US7227696B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 23.8
- f_number: 2.87 to 5.86
- half_field_deg: 29.3 to 8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.97 to 23.8 mm at f/2.87
to 5.86, with a half field of 29.3 to 8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.87 | 29.3 | 20.83 | 8.73 | 1.53 | 0.905732 |
| 2 | 14.87 | not given | not given | 5.18 | 17.51 | 1.48 | 0.916744 |
| 3 | 23.8 | 5.86 | 8 | 1.23 | 26.29 | 1.43 | 0.948867 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.124 | 1.2 | 1.85135 / 40.1 | element 1 |
| 2 | 5.717 | 1.8 | air | asphere |
| 3 | 9.882 | 2.15 | 1.84666 / 23.9 | element 2 |
| 4 | 29.414 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 4.513 | 1.94 | 1.80447 / 40.9 | element 3, asphere |
| 7 | 7.214 | 0.5 | 1.805181 / 25.4 | element 4 |
| 8 | 3.854 | 0.83 | air |  |
| 9 | 9.715 | 0.5 | 2.00069 / 25.5 | element 5 |
| 10 | 5.594 | 1.8 | 1.772499 / 49.6 | element 6 |
| 11 | -36.753 | d11 | air |  |
| 12 | 11.371 | 1.5 | 1.48749 / 70.2 | element 7 |
| 13 | 50.01 | d13 | air |  |
| 14 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -2.1365 | 9.90788E-04 | -1.06669E-05 | 1.25998E-07 | -5.67618E-10 |
| 6 | -0.423174 | 2.28241E-04 | 6.49652E-06 | 5.91858E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 14.87 | mm | 0.0595 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 23.8 | mm | 0.0952 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
