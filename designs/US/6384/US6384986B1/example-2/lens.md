# Zoom lens, 6 elements, 32.5 to 65 mm, f/4.6 to 6.7

- lens: US6384986B1/example-2
- source: US6384986B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.5 to 65
- f_number: 4.6 to 6.7
- half_field_deg: 33.65 to 18.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and optical apparatus having the
same". It has 6 elements and 2 aspheric surfaces. The focal length is 32.5 to 65 mm at f/4.6 to 6.7,
with a half field of 33.65 to 18.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 32.5 | 4.6 | 33.65 | 9.22 | 9.831635 |
| 2 | 42.1 | not given | not given | 6.04 | 19.132541 |
| 3 | 65 | 6.7 | 18.4 | 2.25 | 41.303658 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.571 | 2.3 | 1.48749 / 70.2 | element 1 |
| 2 | 56.79 | 0.79 | air |  |
| 3 | -22.064 | 1.37 | 1.834 / 37.2 | element 2 |
| 4 | 40.56 | 0.64 | air |  |
| 5 | -60.126 | 1.75 | 1.688931 / 31.1 | element 3 |
| 6 | -31.198 | 1.51 | air | asphere |
| 7 | 26.838 | 3.8 | 1.48749 / 70.2 | element 4 |
| 8 | -10.92 | 0.6 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -31.825 | 2.67 | 1.73077 / 40.6 | element 5, asphere |
| 11 | -20.154 | 3.71 | air |  |
| 12 | -8.978 | 1.4 | 1.712995 / 53.8 | element 6 |
| 13 | -47.202 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.41983E-04 | 1.49595E-06 | 2.36383E-08 | 0 |
| 10 | 0 | 6.99867E-05 | 3.82348E-07 | 5.29087E-09 | 3.39176E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.5 | mm | 0.13 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 42.1 | mm | 0.168 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 65 | mm | 0.26 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
