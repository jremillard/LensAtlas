# Zoom lens, 8 elements, 5.99 to 21.22 mm, f/2.88 to 5.5

- lens: US6989943B2/example-3
- source: US6989943B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.99 to 21.22
- f_number: 2.88 to 5.5
- half_field_deg: 37.25 to 12.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having zoom lens system". It has 8 elements and 2 aspheric surfaces. The focal length is 5.99 to
21.22 mm at f/2.88 to 5.5, with a half field of 37.25 to 12.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.99 | 2.88 | 37.25 | 25.64 | 4.16 | 4.76 | 1.415889 |
| 2 | 14.32 | not given | not given | 6.58 | 3.25 | 15.23 | 1.40939 |
| 3 | 21.22 | 5.5 | 12.1 | 2.27 | 3.85 | 23.47 | 1.405049 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.993 | 1.7 | 1.80238 / 40.8 | element 1 |
| 2 | 9.752 | 1.67 | air | asphere |
| 3 | 30.104 | 1 | 1.834807 / 42.7 | element 2 |
| 4 | 8.61 | 2.86 | air |  |
| 5 | 13.573 | 2.7 | 1.84666 / 23.9 | element 3 |
| 6 | 44.148 | d6 | air |  |
| 7 | infinity | 0.8 | air | stop |
| 8 | 9.167 | 2.3 | 1.583126 / 59.4 | element 4 |
| 9 | -185.071 | 1.15 | air |  |
| 10 | 10.575 | 3.18 | 1.72727 / 40.6 | element 5, asphere |
| 11 | -11.707 | 0.7 | 1.72825 / 28.5 | element 6 |
| 12 | 5.908 | d12 | air |  |
| 13 | 21.517 | 2.62 | 1.496999 / 81.5 | element 7 |
| 14 | -58.326 | d14 | air |  |
| 15 | 18.929 | 1.65 | 1.48749 / 70.2 | element 8 |
| 16 | -1220.307 | 1 | air |  |
| 17 | infinity | 2.4 | 1.51633 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.689619 | -2.19308E-05 | -2.01588E-06 | 1.78555E-08 | -1.62046E-10 |
| 10 | -0.867316 | -8.58964E-05 | -3.49228E-06 | 9.91722E-10 | -2.01219E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.99 | mm | 0.024 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.32 | mm | 0.0573 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 21.22 | mm | 0.0849 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
