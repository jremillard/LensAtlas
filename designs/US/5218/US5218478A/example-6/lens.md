# Zoom lens, 3 elements, 39.29 to 67.7 mm, f/7.14 to 12.32

- lens: US5218478A/example-6
- source: US5218478A
- example: Example 6, in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.29 to 67.7
- f_number: 7.14 to 12.32
- half_field_deg: 30.86 to 17.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Small-sized zoom lens". It has 3 elements and
2 aspheric surfaces. The focal length is 39.29 to 67.7 mm at f/7.14 to 12.32, with a half field of
30.86 to 17.71 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d7 |
|---|---|---|---|---|---|
| 1 | 39.29 | 7.14 | 30.865 | 27.76 | 7.157656 |
| 2 | 53.44 | not given | not given | 17.78 | 26.456852 |
| 3 | 67.7 | 12.32 | 17.715 | 11.93 | 45.954001 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 600.08 | 1.5 | 1.58376 / 30.2 | element 1, asphere |
| 2 | 34.81 | 11.9 | air |  |
| 3 | 32.3 | 3 | 1.48749 / 70.2 | element 2 |
| 4 | -20.42 | 4.34 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | -18.81 | 1.7 | 1.58376 / 30.2 | element 3, asphere |
| 7 | -68.57 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.6E-05 | -9.17E-08 | 1.06E-09 | -1.22E-11 |
| 6 | 0 | -5.31E-06 | -2.02E-07 | 1.82E-09 | -3.62E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.29 | mm | 0.157 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 53.44 | mm | 0.214 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed angles are the same as in example 5, which has a shorter focal length of 36.20. For
  39.29 an angle of 28.8 degrees at the short end would be expected.
