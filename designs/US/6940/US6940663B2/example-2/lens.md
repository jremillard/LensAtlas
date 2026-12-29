# Zoom lens, 9 elements, 39.08 to 174.76 mm, f/5.76 to 13.18

- lens: US6940663B2/example-2
- source: US6940663B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.08 to 174.76
- f_number: 5.76 to 13.18
- half_field_deg: 28.95 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 39.08 to 174.76 mm at f/5.76 to 13.18, with a half field of
28.95 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.08 | 5.76 | 28.95 | 3.13 | 0.98 | 12.15 | 10.220605 |
| 2 | 82.64 | not given | not given | 10.44 | 0.82 | 5 | 35.238106 |
| 3 | 174.76 | 13.18 | 7.05 | 13.5 | 1.92 | 0.84 | 87.006024 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.489 | 0.9 | 1.84666 / 23.9 | element 1 |
| 2 | -47.759 | 0.15 | air |  |
| 3 | 22.054 | 2.7 | 1.48749 / 70.2 | element 2 |
| 4 | -92.359 | d4 | air |  |
| 5 | -24.841 | 0.8 | 1.772499 / 49.6 | element 3 |
| 6 | 235.686 | 1.6 | 1.755199 / 27.5 | element 4 |
| 7 | -27.374 | d7 | air |  |
| 8 | -34.607 | 2.3 | 1.518229 / 58.9 | element 5 |
| 9 | -9.669 | 0.8 | 1.834 / 37.2 | element 6 |
| 10 | -43.928 | 1.78 | air |  |
| 11 | infinity | 1.2 | air | stop |
| 12 | 49.79 | 3.1 | 1.583126 / 59.4 | element 7 |
| 13 | -14.33 | d13 | air | asphere |
| 14 | -95.746 | 2.8 | 1.58306 / 30.2 | element 8 |
| 15 | -29.846 | 2.58 | air | asphere |
| 16 | -10.474 | 1.2 | 1.712995 / 53.9 | element 9 |
| 17 | 216.915 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 5.43833E-05 | 3.65425E-07 | -9.33234E-09 | 9.66944E-11 |
| 15 | 0 | -1.08577E-04 | -4.13973E-07 | -8.98172E-10 | -5.71439E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.08 | mm | 0.156 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 82.64 | mm | 0.331 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 174.76 | mm | 0.699 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the asphere is printed with "D h^7"; this is taken as a misprint of h^8, since all
  its other powers are even.
