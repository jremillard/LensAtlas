# Zoom lens, 11 elements, 36 to 160 mm, f/5 to 13

- lens: US6661584B2/example-11
- source: US6661584B2
- example: Example 11, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 160
- f_number: 5 to 13
- half_field_deg: 31.05 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and camera having the zoom lens".
It has 11 elements and one aspheric surface. The focal length is 36 to 160 mm at f/5 to 13, with a
half field of 31.05 to 7.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 5 | 31.05 | 0.64 | 5.3 | 10.93 | 7.824842 |
| 2 | 56.5 | not given | not given | 4.09 | 5.01 | 7.08 | 21.128988 |
| 3 | 160 | 13 | 7.7 | 18.31 | 5.58 | 0.6 | 69.659871 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.731 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -30.542 | 0.12 | air |  |
| 3 | 38.683 | 2.2 | 1.48749 / 70.2 | element 2 |
| 4 | -38.683 | d4 | air |  |
| 5 | -28.718 | 0.7 | 1.804 / 46.6 | element 3 |
| 6 | 173.812 | 1.23 | air |  |
| 7 | 1049.508 | 1.4 | 1.84666 / 23.9 | element 4 |
| 8 | -36.308 | 0.7 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -12.156 | 0.8 | 1.743198 / 49.3 | element 5, asphere |
| 11 | -23.572 | 1.78 | air |  |
| 12 | -42.639 | 2.05 | 1.48749 / 70.2 | element 6 |
| 13 | -11.663 | 0.18 | air |  |
| 14 | 23.517 | 0.8 | 1.84666 / 23.9 | element 7 |
| 15 | 14.853 | 4.2 | 1.48749 / 70.2 | element 8 |
| 16 | -27.051 | d16 | air |  |
| 17 | -34.897 | 2.6 | 1.84666 / 23.9 | element 9 |
| 18 | -16.651 | 0.91 | air |  |
| 19 | -16.939 | 1.1 | 1.772499 / 49.6 | element 10 |
| 20 | 192.888 | 3.74 | air |  |
| 21 | -16.855 | 1.2 | 1.772499 / 49.6 | element 11 |
| 22 | -76.582 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -4.09132E-05 | -7.66674E-07 | 1.11392E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 56.5 | mm | 0.226 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 160 | mm | 0.64 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
