# Zoom lens, 7 elements, 28.93 to 78 mm, f/3.6 to 9.71

- lens: US5687027A/example-4
- source: US5687027A
- example: Example 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.93 to 78
- f_number: 3.6 to 9.71
- half_field_deg: 36.8 to 15.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for optical apparatus such as
camera". It has 7 elements and 2 aspheric surfaces. The focal length is 28.93 to 78 mm at f/3.6 to
9.71, with a half field of 36.8 to 15.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 |
|---|---|---|---|---|---|
| 1 | 28.93 | 3.6 | 36.8 | 12.56 | 6.422578 |
| 2 | 56.9 | not given | not given | 4.49 | 33.814819 |
| 3 | 78 | 9.71 | 15.5 | 2.23 | 54.535907 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.42 | 1.5 | 1.51633 / 64.2 | element 1 |
| 2 | 536.58 | 1.22 | air |  |
| 3 | -16.84 | 1.29 | 1.73077 / 40.6 | element 2 |
| 4 | 146.52 | 2.66 | air | asphere |
| 5 | 370.57 | 2.36 | 1.48749 / 70.2 | element 3 |
| 6 | -18.03 | 0.5 | air |  |
| 7 | 56.8 | 3.27 | 1.48749 / 70.2 | element 4 |
| 8 | -14.89 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -29.76 | 0.05 | 1.52421 / 51.4 | element 5, asphere |
| 11 | -100 | 3.1 | 1.62004 / 36.3 | element 6 |
| 12 | -18.12 | 3.75 | air |  |
| 13 | -10.4 | 1.3 | 1.80609 / 41 | element 7 |
| 14 | -67.66 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9E-05 | 8.511E-07 | -1.45E-09 | 0 |
| 10 | 0 | 6.283E-05 | 1.671E-07 | 5.504E-10 | 4.164E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.93 | mm | 0.116 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 56.9 | mm | 0.228 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 78 | mm | 0.312 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
