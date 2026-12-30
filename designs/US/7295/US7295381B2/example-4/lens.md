# Zoom lens, 7 elements, 7.6 to 21.6 mm, f/2.9 to 5

- lens: US7295381B2/example-4
- source: US7295381B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.6 to 21.6
- f_number: 2.9 to 5
- half_field_deg: 30.3 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 7.6 to 21.6 mm at f/2.9 to
5, with a half field of 30.3 to 11.6 degrees. The table gives 3 positions.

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
| 1 | 7.6 | 2.9 | 30.3 | 13.97 | 5.34 | 5.48 | 0.505199 |
| 2 | 14.76 | not given | not given | 4.09 | 10.69 | 7.27 | 0.503718 |
| 3 | 21.6 | 5 | 11.6 | 1.7 | 20.4 | 4.69 | 0.502694 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -47.076 | 0.8 | 1.622992 / 58.2 | element 1 |
| 2 | 7.227 | 1.6 | air |  |
| 3 | 7.806 | 1.4 | 1.84666 / 23.9 | element 2 |
| 4 | 10.333 | d4 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 6.019 | 2.5 | 1.772499 / 49.6 | element 3, asphere |
| 7 | -22.273 | 0.5 | 1.647689 / 33.8 | element 4 |
| 8 | 4.928 | 0.89 | air |  |
| 9 | 14.41 | 0.7 | 1.84666 / 23.9 | element 5 |
| 10 | 7.836 | 1.55 | 1.806098 / 40.9 | element 6 |
| 11 | -50.12 | d11 | air |  |
| 12 | 183.007 | 1.6 | 1.48749 / 70.2 | element 7 |
| 13 | -21.208 | d13 | air | asphere |
| 14 | infinity | 2.46 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 6 | -1.7311 | 7.3101E-04 | -1.59673E-07 |
| 13 | -1.26766 | -1.55573E-05 | -2.8185E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.6 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.76 | mm | 0.059 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 21.6 | mm | 0.0864 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
