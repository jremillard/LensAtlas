# Zoom lens, 6 elements, 7.81 to 23.4 mm, f/2.7 to 5

- lens: US6943962B2/example-3
- source: US6943962B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.81 to 23.4
- f_number: 2.7 to 5
- half_field_deg: 29.6 to 10.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements and 2
aspheric surfaces. The focal length is 7.81 to 23.4 mm at f/2.7 to 5, with a half field of 29.6 to
10.75 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.81 | 2.7 | 29.6 | 16.84 | 7.61 | 4.39 | 1.000941 |
| 2 | 15.15 | not given | not given | 5.83 | 16.91 | 3.71 | 1.011522 |
| 3 | 23.4 | 5 | 10.75 | 2.04 | 27.2 | 2.04 | 1.024225 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.542 | 1.5 | 1.6779 / 55.3 | element 1 |
| 2 | 5.272 | 1.82 | air | asphere |
| 3 | 8.506 | 2.2 | 1.69895 / 30.1 | element 2 |
| 4 | 20.392 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 5.699 | 2.6 | 1.8061 / 40.7 | element 3, asphere |
| 7 | 33.105 | 0.6 | 1.80518 / 25.4 | element 4 |
| 8 | 4.957 | 0.9 | air |  |
| 9 | 17.71 | 1.8 | 1.6516 / 58.5 | element 5 |
| 10 | -20.404 | d10 | air |  |
| 11 | 13.49 | 1.8 | 1.48749 / 70.2 | element 6 |
| 12 | 165.216 | d12 | air |  |
| 13 | infinity | 2.5 | 1.51633 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -1.98991 | 1.18431E-03 | -8.37667E-06 | 1.06596E-07 |
| 6 | -0.280267 | -3.83945E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.81 | mm | 0.0312 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 15.15 | mm | 0.0606 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
