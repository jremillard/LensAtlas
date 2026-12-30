# Zoom lens, 7 elements, 5.93 to 22.74 mm, f/2.85 to 5.73

- lens: US7227696B1/example-3
- source: US7227696B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 22.74
- f_number: 2.85 to 5.73
- half_field_deg: 29.45 to 8.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 7 elements and 2 aspheric surfaces. The focal length is 5.93 to 22.74 mm at f/2.85
to 5.73, with a half field of 29.45 to 8.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.85 | 29.45 | 20.07 | 7.62 | 2.78 | 0.90014 |
| 2 | 14.32 | not given | not given | 5.07 | 16.28 | 2.73 | 0.900098 |
| 3 | 22.74 | 5.73 | 8.4 | 1.14 | 24.93 | 2.68 | 0.91256 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.706 | 1.4 | 1.8596 / 40.4 | element 1 |
| 2 | 5.639 | 1.8 | air | asphere |
| 3 | 9.685 | 2.15 | 1.84666 / 23.9 | element 2 |
| 4 | 27.516 | d4 | air |  |
| 5 | infinity | -0.5 | air | stop |
| 6 | 5.422 | 1.8 | 1.80447 / 40.9 | element 3, asphere |
| 7 | 8.653 | 0.2 | air |  |
| 8 | 6.686 | 0.7 | 1.761821 / 26.5 | element 4 |
| 9 | 4.624 | 0.83 | air |  |
| 10 | 15.406 | 0.5 | 2.187 / 24 | element 5 |
| 11 | 6.37 | 1.8 | 1.804 / 46.6 | element 6 |
| 12 | -18.67 | d12 | air |  |
| 13 | 14.038 | 1.5 | 1.48749 / 70.2 | element 7 |
| 14 | 113.45 | d14 | air |  |
| 15 | infinity | 1.4 | 1.51633 / 64.1 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.99863 | 9.37155E-04 | -6.39487E-06 | 8.78059E-09 | 7.48206E-10 |
| 6 | -0.464253 | 6.78602E-05 | 1.90961E-06 | 6.75275E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 14.32 | mm | 0.0573 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 22.74 | mm | 0.091 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
