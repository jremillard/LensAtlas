# Zoom lens, 10 elements, 21.42 to 29.48 mm, f/3.6 to 4.6

- lens: US5574599A/example-13
- source: US5574599A
- example: Example 13, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 21.42 to 29.48
- f_number: 3.6 to 4.6
- half_field_deg: 45.3 to 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and zooming method". It has 10
elements and one aspheric surface. The focal length is 21.42 to 29.48 mm at f/3.6 to 4.6, with a
half field of 45.3 to 36.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.565 behind surface 10, the middle of the space.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d15 | d19 |
|---|---|---|---|---|---|---|
| 1 | 21.42 | 3.6 | 45.3 | 7.55 | 8.21 | 8.141056 |
| 2 | 25.51 | not given | not given | 4.53 | 7.39 | 11.601017 |
| 3 | 29.48 | 4.6 | 36.2 | 2.43 | 6.57 | 15.057216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 181.65 | 1.64 | 1.804 / 46.6 | element 1 |
| 2 | 13.07 | 5.82 | air |  |
| 3 | 16.81 | 3.28 | 1.80518 / 25.4 | element 2 |
| 4 | 23.28 | d4 | air |  |
| 5 | 63.88 | 3.15 | 1.58313 / 59.4 | element 3, asphere |
| 6 | -23.56 | 0.25 | air |  |
| 7 | 18.49 | 5.04 | 1.6393 / 44.9 | element 4 |
| 8 | -12.55 | 1.89 | 1.8061 / 41 | element 5 |
| 9 | 28.91 | 1.39 | air |  |
| 10 | 20.69 | 1.13 | air |  |
| 11 | 21.37 | 3.32 | 1.6968 / 55.5 | element 6 |
| 12 | -26.39 | 1.26 | 1.80518 / 25.4 | element 7 |
| 13 | 18.26 | 1.01 | air |  |
| 14 | 227.69 | 2.77 | 1.6668 / 33 | element 8 |
| 15 | -17.94 | d15 | air |  |
| 16 | 126.6 | 3.15 | 1.68893 / 31.1 | element 9 |
| 17 | -47.91 | 3.49 | air |  |
| 18 | -17.61 | 1.51 | 1.713 / 53.8 | element 10 |
| 19 | -449.15 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -1.1E-06 | 1.24E-07 | -9.73E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.42 | mm | 0.0857 | printed | lens table of Example 13 in text.md |
| f_2 | focal length | position 2 | 25.51 | mm | 0.102 | printed | lens table of Example 13 in text.md |
| f_3 | focal length | position 3 | 29.48 | mm | 0.118 | printed | lens table of Example 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: with the printed numbers the spot on the axis is larger than without them, so one of them
  is probably a misprint. They are left as printed.
