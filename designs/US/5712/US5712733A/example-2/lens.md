# Zoom lens, 10 elements, 1 to 11.95 mm, f/1.75 to 2

- lens: US5712733A/example-2
- source: US5712733A
- example: Example 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.95
- f_number: 1.75 to 2
- half_field_deg: 31.35 to 2.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and one aspheric surface. The focal length is 1 to 11.95 mm at f/1.75 to 2, with a half
field of 31.35 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.75 | 31.35 | 0.25 | 4.97 | 1.34 | 1.408767 |
| 2 | 5.25 | not given | not given | 3.96 | 1.26 | 0.61 | 2.136071 |
| 3 | 11.95 | 2 | 2.9 | 5 | 0.22 | 1.37 | 1.379099 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.923 | 0.32 | 1.84666 / 23.8 | element 1 |
| 2 | 6.164 | 1.44 | 1.603112 / 60.7 | element 2 |
| 3 | -57.938 | 0.05 | air |  |
| 4 | 5.395 | 0.76 | 1.712995 / 53.8 | element 3 |
| 5 | 14.178 | d5 | air |  |
| 6 | 6.003 | 0.15 | 1.882997 / 40.8 | element 4 |
| 7 | 1.515 | 0.66 | air |  |
| 8 | -2.588 | 0.15 | 1.772499 / 49.6 | element 5 |
| 9 | 2.545 | 0.21 | air |  |
| 10 | 3.221 | 0.45 | 1.84666 / 23.8 | element 6 |
| 11 | -11.33 | d11 | air |  |
| 12 | infinity | 0.77 | air | stop |
| 13 | 3.596 | 0.94 | 1.603112 / 60.7 | element 7 |
| 14 | -6.875 | 0.14 | air |  |
| 15 | -2.682 | 0.25 | 1.804 / 46.6 | element 8 |
| 16 | -3.503 | d16 | air |  |
| 17 | 2.969 | 0.17 | 1.84666 / 23.8 | element 9 |
| 18 | 1.483 | 0.99 | 1.583126 / 59.4 | element 10 |
| 19 | -4.757 | 0.75 | air | asphere |
| 20 | infinity | 0.87 | 1.51633 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -5.047 | 5.7E-03 | -1.216E-02 | 8.139E-03 | -2.662E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 5.25 | mm | 0.021 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 11.95 | mm | 0.0478 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
