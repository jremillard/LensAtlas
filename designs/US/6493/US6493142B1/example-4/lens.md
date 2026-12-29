# Zoom lens, 10 elements, 24.7 to 70.3 mm, f/4.6 to 10.1

- lens: US6493142B1/example-4
- source: US6493142B1
- example: Example 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 70.3
- f_number: 4.6 to 10.1
- half_field_deg: 35 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 10 elements and 2 aspheric surfaces. The focal length is 24.7 to 70.3 mm at f/4.6 to
10.1, with a half field of 35 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d17 | d21 |
|---|---|---|---|---|---|
| 1 | 24.7 | 4.6 | 35 | 11.4 | 5.839278 |
| 2 | 50.16 | not given | not given | 3.73 | 32.398766 |
| 3 | 70.3 | 10.1 | 13.8 | 1.6 | 53.382853 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.674 | 1.54 | 1.712995 / 53.8 | element 1 |
| 2 | 9626.637 | 0.61 | air |  |
| 3 | -48.948 | 1 | 1.620041 / 36.3 | element 2 |
| 4 | 143.54 | 1 | air |  |
| 5 | -62.552 | 1.48 | 1.834 / 37.2 | element 3 |
| 6 | -28.809 | 0.2 | air |  |
| 7 | -27.238 | 1 | 1.563839 / 60.7 | element 4 |
| 8 | 475.128 | 0.55 | air |  |
| 9 | 70.013 | 1 | 1.72727 / 40.6 | element 5 |
| 10 | 53.097 | 0.64 | air | asphere |
| 11 | -58.004 | 3.4 | 1.51633 / 64.2 | element 6 |
| 12 | -6.932 | 1.58 | 1.799516 / 42.2 | element 7 |
| 13 | -12.693 | 0.94 | air |  |
| 14 | -54.56 | 2.3 | 1.48749 / 70.2 | element 8 |
| 15 | -9.37 | 0.5 | air |  |
| 16 | infinity | 0.1 | air | stop |
| 17 | infinity | d17 | air |  |
| 18 | -40.603 | 2.3 | 1.72782 / 40.6 | element 9 |
| 19 | -18.218 | 3.12 | air | asphere |
| 20 | -9.084 | 1.7 | 1.804 / 46.6 | element 10 |
| 21 | -76.462 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 3.58997 | 2.57337E-04 | 2.81184E-06 | 6.30588E-08 | 2.10084E-09 |
| 19 | 3.58997 | -1.41948E-05 | 8.21064E-07 | -3.15838E-08 | 4.0665E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 50.16 | mm | 0.201 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 70.3 | mm | 0.281 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
