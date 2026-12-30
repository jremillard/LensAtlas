# Zoom lens, 11 elements, 6.26 to 60.91 mm, f/1.85 to 3

- lens: US7199942B2/example-1
- source: US7199942B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.26 to 60.91
- f_number: 1.85 to 3
- half_field_deg: 27.6 to 3.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the zoom lens system". It has 11 elements and 2 aspheric surfaces. The focal length is
6.26 to 60.91 mm at f/1.85 to 3, with a half field of 27.6 to 3.1 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.26 | 1.85 | 27.6 | 0.7 | 19.23 | 5.34 | 7.48 | 0.994551 |
| 2 | 19.41 | not given | not given | 12.16 | 7.77 | 2.39 | 10.42 | 1.001679 |
| 3 | 60.91 | 3 | 3.1 | 19.18 | 0.75 | 9.66 | 3.15 | 0.996328 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.455 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 21.767 | 4.8 | 1.48749 / 70.2 | element 2 |
| 3 | -302.945 | 0.2 | air |  |
| 4 | 20.075 | 3.05 | 1.603112 / 60.6 | element 3 |
| 5 | 68.71 | d5 | air |  |
| 6 | 67.686 | 0.7 | 1.882997 / 40.8 | element 4 |
| 7 | 6.518 | 2.55 | air |  |
| 8 | -20.228 | 0.6 | 1.48749 / 70.2 | element 5 |
| 9 | 13.17 | 0.75 | air |  |
| 10 | 11.499 | 1.4 | 1.92286 / 18.9 | element 6 |
| 11 | 28.242 | d11 | air |  |
| 12 | 10.234 | 2.7 | 1.6935 / 53.2 | element 7, asphere |
| 13 | infinity | 1.3 | air |  |
| 14 | infinity | 2.2 | air | stop |
| 15 | 57.675 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 9.699 | 0.4 | air |  |
| 17 | 14.563 | 1.9 | 1.583126 / 59.4 | element 9, asphere |
| 18 | -46.395 | d18 | air |  |
| 19 | 15.479 | 2.2 | 1.804 / 46.6 | element 10 |
| 20 | -19.786 | 0.6 | 1.84666 / 23.9 | element 11 |
| 21 | -300.001 | d21 | air |  |
| 22 | infinity | 2.21 | 1.51633 / 64.1 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 12 | -0.243759 | -5.03257E-05 | -3.0348E-07 |
| 17 | -0.791694 | -6.71555E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.26 | mm | 0.025 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 19.41 | mm | 0.0776 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 60.91 | mm | 0.244 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
