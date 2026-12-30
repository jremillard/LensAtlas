# Zoom lens, 6 elements, 4.4 to 13.2 mm, f/2.8 to 4.3

- lens: US7540671B2/example-7
- source: US7540671B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 13.2
- f_number: 2.8 to 4.3
- half_field_deg: 3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Variable-power optical system and electronic
device using same". It has 6 elements and 5 aspheric surfaces. The focal length is 4.4 to 13.2 mm at
f/2.8 to 4.3, with a half field of 3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d5 | d6 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.8 | 3 | 0.21 | 4.45 | 1.86 | 0.36 | 3.24 | 0.715066 |
| 2 | 7.6 | 3.3 | not given | 1.63 | 1.68 | 1.55 | 1.53 | 3.73 | 0.679135 |
| 3 | 13.2 | 4.3 | not given | 3 | 0.16 | 0.1 | 2.25 | 4.61 | 0.697641 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.444 | 1.11 | 1.497 / 81.54 | element 1, asphere |
| 2 | -10.268 | d2 | air |  |
| 3 | -6.588 | 0.6 | 1.816 / 46.62 | element 2, asphere |
| 4 | 4.66 | 0.81 | 1.84666 / 23.78 | element 3 |
| 5 | 10.739 | d5 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | 2.889 | 1.73 | 1.72916 / 54.68 | element 4, asphere |
| 8 | -6.939 | 0.1 | air |  |
| 9 | -296.907 | 1 | 1.84666 / 23.78 | element 5 |
| 10 | 2.764 | d10 | air | asphere |
| 11 | 10.958 | 0.69 | 1.84666 / 23.78 | element 6, asphere |
| 12 | -38.512 | d12 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -8.941 | -3.90951E-04 | -1.51396E-05 | -1.67063E-07 | 1.78319E-05 |
| 3 | -8.941 | -2.25798E-03 | 1.84228E-04 | -6.78364E-06 | 1.78319E-05 |
| 7 | 0.149 | -5.76087E-03 | -3.03438E-04 | -1.86281E-04 | 1.78319E-05 |
| 10 | -0.789 | 1.46423E-02 | 1.70602E-03 | -1.02432E-04 | 0 |
| 11 | -1.302 | 1.4275E-03 | 3.40229E-05 | -3.10139E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 7.6 | mm | 0.051 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
