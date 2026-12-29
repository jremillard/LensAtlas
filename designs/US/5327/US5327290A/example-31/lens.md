# Zoom lens, 4 elements, 36.2 to 77.5 mm, f/3.6 to 7.8

- lens: US5327290A/example-31
- source: US5327290A
- example: Example 31, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.5
- f_number: 3.6 to 7.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 4 aspheric surfaces. The focal length is 36.2 to 77.5 mm at f/3.6 to 7.8. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 36.2 | 3.6 | not given | 13.951 | 9.867929 |
| 2 | 53 | 5.3 | not given | 7.943 | 27.398442 |
| 3 | 77.5 | 7.8 | not given | 3.85 | 52.965436 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.322 | 2.3 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 12.723 | 3.875 | air | asphere |
| 3 | 35.181 | 4.13 | 1.493 / 58.34 | element 2 |
| 4 | -10.98 | d4 | air | asphere |
| 5 | -27.61 | 3.68 | 1.493 / 58.34 | element 3, asphere |
| 6 | -20.475 | 4.852 | air |  |
| 7 | -10.953 | 1 | 1.72 / 50.31 | element 4 |
| 8 | -34.678 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.04342 | -3.6046E-04 | -6.2131E-06 | 7.2014E-08 | 6.3443E-10 | -1.166E-09 | -4.3043E-11 | -3.9259E-12 |
| 2 | 0.2515 | -2.968E-04 | -4.4849E-06 | 7.6943E-07 | 9.4109E-08 | 6.9823E-09 | 2.3641E-11 | 9.3349E-15 |
| 4 | 0.1804 | 3.6394E-05 | -4.5598E-07 | 1.3964E-07 | 2.5012E-08 | 2.3532E-09 | 6.4998E-11 | 4.0513E-12 |
| 5 | -0.0233 | 7.2747E-05 | -5.0282E-06 | 6.1192E-07 | 4.2032E-08 | -2.1139E-09 | -5.1894E-11 | -2.0801E-12 |

| surface | A11 | A12 |
|---|---|---|
| 1 | -3.6425E-13 | -3.4643E-14 |
| 2 | -1.4338E-13 | -2.2658E-14 |
| 4 | 1.9753E-13 | 3.9046E-15 |
| 5 | 2.2556E-13 | 6.5815E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 31 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | lens table of Example 31 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | lens table of Example 31 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
