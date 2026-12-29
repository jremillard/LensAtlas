# Zoom lens, 6 elements, 39.141 to 116.399 mm, f/4.63 to 10.78

- lens: US6236522B1/example-9
- source: US6236522B1
- example: Example 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.141 to 116.399
- f_number: 4.63 to 10.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.141 to 116.399 mm at f/4.63 to 10.78. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39.141 | 4.626 | not given | 2 | 2.983 | 15.362 | 9.654974 |
| 2 | 67.501 | 7.063 | not given | 4.635 | 7.11 | 7.213 | 31.681385 |
| 3 | 116.399 | 10.784 | not given | 9.252 | 9.587 | 2 | 69.26784 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.8043 | 1.8 | 1.78472 / 25.68 | element 1 |
| 2 | -13020 | 0.15 | air |  |
| 3 | 22.6851 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 100.1938 | d4 | air |  |
| 5 | 25.7444 | 2.1 | 1.6727 / 32.1 | element 3 |
| 6 | 124.6226 | 0.9 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -15.5516 | 1.6 | 1.78472 / 25.68 | element 4 |
| 9 | -22.1916 | 3.5304 | air |  |
| 10 | 167.7255 | 3.8 | 1.497 / 81.54 | element 5 |
| 11 | -16.9846 | d11 | air | asphere |
| 12 | -14.2854 | 1.9 | 1.497 / 81.54 | element 6, asphere |
| 13 | 87.4736 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.5471 | 7.3179E-05 | 3.4311E-07 | -3.169E-09 | 5.2761E-11 |
| 12 | -1.1762 | 1.7941E-05 | 1.1873E-07 | -1.238E-09 | 2.2509E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.141 | mm | 0.157 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 67.501 | mm | 0.27 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 116.399 | mm | 0.466 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
