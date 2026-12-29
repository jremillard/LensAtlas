# Zoom lens, 8 elements, 30.86 to 87.5 mm, f/4.6 to 10.1

- lens: US6493142B1/example-5
- source: US6493142B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.86 to 87.5
- f_number: 4.6 to 10.1
- half_field_deg: 29.25 to 11.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and photographing apparatus having
it". It has 8 elements and one aspheric surface. The focal length is 30.86 to 87.5 mm at f/4.6 to
10.1, with a half field of 29.25 to 11.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d16 |
|---|---|---|---|---|---|
| 1 | 30.86 | 4.6 | 29.25 | 10.2 | 6.59274 |
| 2 | 62.18 | not given | not given | 2.9 | 33.884987 |
| 3 | 87.5 | 10.1 | 11.2 | 0.82 | 55.985928 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.049 | 1.53 | 1.712995 / 53.8 | element 1 |
| 2 | 51.417 | 0.75 | air |  |
| 3 | -17.189 | 1.5 | 1.806098 / 41 | element 2 |
| 4 | 18.285 | 0.41 | air |  |
| 5 | 60.465 | 1.99 | 1.701536 / 41.2 | element 3 |
| 6 | -16.269 | 0.2 | air |  |
| 7 | 59.375 | 2.14 | 1.48749 / 70.2 | element 4 |
| 8 | -17.45 | 0.9 | 1.882997 / 40.8 | element 5 |
| 9 | -33.825 | 1.08 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | -53.65 | 1.68 | 1.51633 / 64.2 | element 6 |
| 12 | -12.99 | d12 | air |  |
| 13 | -98.172 | 2.71 | 1.58306 / 30.2 | element 7, asphere |
| 14 | -43.218 | 4.32 | air |  |
| 15 | -8.88 | 1.2 | 1.712995 / 53.8 | element 8 |
| 16 | -36.615 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 9.86757E-05 | 7.76743E-07 | 5.96621E-09 | -4.81533E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.86 | mm | 0.123 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 62.18 | mm | 0.249 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 87.5 | mm | 0.35 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
