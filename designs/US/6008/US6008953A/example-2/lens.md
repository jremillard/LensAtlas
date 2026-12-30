# Zoom lens, 6 elements, 28.95 to 78 mm, f/3.62 to 9.75

- lens: US6008953A/example-2
- source: US6008953A
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.95 to 78
- f_number: 3.62 to 9.75
- half_field_deg: 36.75 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 3 aspheric
surfaces. The focal length is 28.95 to 78 mm at f/3.62 to 9.75, with a half field of 36.75 to 15.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 28.95 | 3.62 | 36.75 | 11.59 | 7.558781 |
| 2 | 56.91 | not given | not given | 3.65 | 36.449132 |
| 3 | 78 | 9.75 | 15.5 | 1.43 | 58.23932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26 | 1.5 | 1.72874 / 49.2 | element 1 |
| 2 | 251.52 | 0.37 | air | asphere |
| 3 | 173.85 | 4.8 | 1.575 / 41.5 | element 2 |
| 4 | -8.8 | 1.84 | 1.84665 / 23.8 | element 3 |
| 5 | -14.27 | 1.62 | air |  |
| 6 | -71.33 | 2.78 | 1.48749 / 70.2 | element 4 |
| 7 | -12.13 | 0.5 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -67.96 | 3.13 | 1.72874 / 49.2 | element 5, asphere |
| 10 | -32.96 | 4.61 | air | asphere |
| 11 | -10.41 | 1.5 | 1.77249 / 49.6 | element 6 |
| 12 | -55.09 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -4550 | 2.023E-04 | 1.695E-07 | 3.029E-08 | -3.671E-11 |
| 9 | 50.91 | 6.747E-05 | 4.808E-07 | -1.369E-09 | 1.273E-10 |
| 10 | 0 | -1.104E-05 | 2.762E-07 | -1.019E-08 | 1.538E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.95 | mm | 0.116 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 56.91 | mm | 0.228 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
