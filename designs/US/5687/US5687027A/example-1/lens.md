# Zoom lens, 7 elements, 39.2 to 101.5 mm, f/3.91 to 10.13

- lens: US5687027A/example-1
- source: US5687027A
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.2 to 101.5
- f_number: 3.91 to 10.13
- half_field_deg: 28.9 to 12.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens for optical apparatus such as
camera". It has 7 elements and 2 aspheric surfaces. The focal length is 39.2 to 101.5 mm at f/3.91
to 10.13, with a half field of 28.9 to 12.05 degrees. The table gives 3 positions.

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
| 1 | 39.2 | 3.91 | 28.9 | 11.18 | 12.781356 |
| 2 | 48.65 | not given | not given | 8.32 | 21.265954 |
| 3 | 101.5 | 10.13 | 12.05 | 2.13 | 68.750919 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.16 | 1.8 | 1.51741 / 52.4 | element 1 |
| 2 | 32.05 | 1.02 | air |  |
| 3 | -23.99 | 1.5 | 1.80516 / 25.4 | element 2 |
| 4 | -47.5 | 3.28 | air | asphere |
| 5 | -81.27 | 2 | 1.48749 / 70.2 | element 3 |
| 6 | -23.77 | 0.28 | air |  |
| 7 | -62.51 | 3 | 1.48749 / 70.2 | element 4 |
| 8 | -12.42 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -41.4 | 3.61 | 1.62004 / 36.3 | element 5 |
| 11 | -15.32 | 3.04 | air |  |
| 12 | -9.8 | 0.05 | 1.52421 / 51.4 | element 6, asphere |
| 13 | -11.6 | 1.3 | 1.804 / 46.6 | element 7 |
| 14 | -246.24 | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.41E-05 | 6.894E-07 | 6.443E-09 | 0 |
| 12 | -0.04134 | 8.892E-05 | 1.36E-06 | -1.373E-08 | 2.038E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2 | mm | 0.157 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 48.65 | mm | 0.195 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 101.5 | mm | 0.406 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
