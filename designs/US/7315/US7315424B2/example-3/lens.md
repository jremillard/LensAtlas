# Zoom lens, 13 elements, 6.33 to 56.99 mm, f/3

- lens: US7315424B2/example-3
- source: US7315424B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 6.33 to 56.99
- f_number: 3
- half_field_deg: 29.45 to 3.6
- wavelength_um: 0.436
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and one aspheric surface. The focal length is 6.33 to 56.99 mm at f/3,
with a half field of 29.45 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.436 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 6.33 | 3 | 29.45 | 0.7 | 20.48 | 1.5 | 6.74 | 3 | 4.264638 |
| 2 | 18.99 | not given | not given | 10.38 | 7.67 | 4.6 | 6.6 | 3.17 | 4.270946 |
| 3 | 56.99 | not given | 3.6 | 19.17 | 1.48 | 1.98 | 9.62 | 0.17 | 4.277314 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.56 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 20.807 | 3.8 | 1.48749 / 70.2 | element 2 |
| 3 | -413.62 | 0.1 | air |  |
| 4 | 20.191 | 2.4 | 1.60311 / 60.6 | element 3 |
| 5 | 77.716 | d5 | air |  |
| 6 | 39.792 | 0.7 | 1.883 / 40.8 | element 4 |
| 7 | 6.059 | 2.83 | air |  |
| 8 | -34.143 | 0.6 | 1.6968 / 55.5 | element 5 |
| 9 | 19.132 | 0.4 | air |  |
| 10 | 11.073 | 1.7 | 1.92286 / 18.9 | element 6 |
| 11 | 29.453 | d11 | air |  |
| 12 | infinity | 1.5 | air | stop |
| 13 | 11.762 | 2 | 1.6935 / 53.2 | element 7 |
| 14 | -40.753 | 3 | air | asphere |
| 15 | 30.184 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 8.205 | 0.27 | 1.35217 / 64 | element 9 |
| 17 | 12.653 | 1.7 | 1.60311 / 60.6 | element 10 |
| 18 | -21.591 | d18 | air |  |
| 19 | -30.483 | 0.7 | 1.48749 / 70.2 | element 11 |
| 20 | 8.689 | d20 | air |  |
| 21 | 13.556 | 3.5 | 1.804 / 46.6 | element 12 |
| 22 | -11.149 | 0.6 | 1.84666 / 23.9 | element 13 |
| 23 | -39.609 | d23 | air |  |
| 24 | infinity | 1.3 | 1.51633 / 64.1 |  |
| 25 | infinity | d25 | air | to the image |

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -169.741 | -1.57759E-04 | 1.38087E-05 | -3.93944E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.33 | mm | 0.0253 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 18.99 | mm | 0.076 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 56.99 | mm | 0.228 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
