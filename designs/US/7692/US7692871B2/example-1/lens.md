# Zoom lens, 13 elements, 5.2 to 102.33 mm, f/2.83 to 5.81

- lens: US7692871B2/example-1
- source: US7692871B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 102.33
- f_number: 2.83 to 5.81
- half_field_deg: 37.6 to 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens device and image pickup apparatus
including the same". It has 13 elements and 2 aspheric surfaces. The focal length is 5.2 to 102.33
mm at f/2.83 to 5.81, with a half field of 37.6 to 2.15 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d21 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.83 | 37.6 | 0.8 | 34.06 | 7.58 | 5.41 | 3.483218 |
| 2 | 32.66 | not given | not given | 28.76 | 5.27 | 9 | 15.45 | 3.48807 |
| 3 | 102.33 | 5.81 | 2.15 | 38.9 | 1.88 | 38.72 | 1.76 | 3.491933 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.925 | 1.9 | 1.8061 / 33.3 | element 1 |
| 2 | 34.767 | 5.93 | 1.496999 / 81.5 | element 2 |
| 3 | 2219.771 | 0.1 | air |  |
| 4 | 33.644 | 4.36 | 1.603112 / 60.6 | element 3 |
| 5 | 125.629 | d5 | air |  |
| 6 | 49.42 | 1 | 1.882997 / 40.8 | element 4 |
| 7 | 8.897 | 3.78 | air |  |
| 8 | 65.877 | 0.85 | 1.882997 / 40.8 | element 5 |
| 9 | 16.096 | 3 | air |  |
| 10 | -47.56 | 0.75 | 1.882997 / 40.8 | element 6 |
| 11 | 74.951 | 0.1 | air |  |
| 12 | 21.945 | 2.31 | 1.92286 / 18.9 | element 7 |
| 13 | -223.123 | d13 | air |  |
| 14 | infinity | 1.39 | air | stop |
| 15 | 10.419 | 3.6 | 1.743198 / 49.3 | element 8, asphere |
| 16 | 35.52 | 1.58 | air |  |
| 17 | 16.696 | 1.05 | 1.8061 / 33.3 | element 9 |
| 18 | 9.948 | 0.28 | air |  |
| 19 | 15.912 | 0.6 | 2.0033 / 28.3 | element 10 |
| 20 | 6.8 | 2.1 | 1.693501 / 53.2 | element 11 |
| 21 | -104.352 | d21 | air |  |
| 22 | infinity | 0 | air |  |
| 23 | 23.724 | 2.85 | 1.73077 / 40.5 | element 12, asphere |
| 24 | -14.113 | 0.5 | 1.717362 / 29.5 | element 13 |
| 25 | 129.973 | d25 | air |  |
| 26 | infinity | 0.75 | 1.51633 / 64.1 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0.0522482 | -5.72674E-05 | -7.74949E-07 | 2.50837E-08 | -6.91845E-10 |
| 23 | -0.438897 | -4.42394E-06 | 5.42763E-07 | -2.0294E-08 | 3.17791E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 32.66 | mm | 0.131 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 102.33 | mm | 0.409 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
