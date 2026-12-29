# Zoom lens, 6 elements, 38 to 105 mm, f/4.6 to 9.2

- lens: US5666233A/example-4
- source: US5666233A
- example: Example 4, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38 to 105
- f_number: 4.6 to 9.2
- half_field_deg: 29.6 to 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Two-unit zoom lens system having a high
zoom ratio". It has 6 elements and 5 aspheric surfaces. The focal length is 38 to 105 mm at f/4.6 to
9.2, with a half field of 29.6 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 38 | 4.6 | 29.6 | 15.08 | 7.339551 |
| 2 | 63.2 | 6.5 | 18.85 | 7.081 | 30.121674 |
| 3 | 105 | 9.2 | 11.6 | 2.279 | 67.910435 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35 | 2 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 35 | 2.3 | air | asphere |
| 3 | 35 | 2 | 1.49241 / 57.66 | element 2, asphere |
| 4 | 35 | 1.5 | air | asphere |
| 5 | 567.45 | 2.5 | 1.834 / 37.16 | element 3 |
| 6 | 19.768 | 9.2 | 1.62041 / 60.27 | element 4 |
| 7 | -14.566 | 1 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -46.164 | 3 | 1.6727 / 32.1 | element 5, asphere |
| 10 | -27.37 | 4.9 | air |  |
| 11 | -11.284 | 1.8 | 1.741 / 52.68 | element 6 |
| 12 | -50.102 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1066E-04 | -1.4425E-07 | 1.8504E-09 | -1.9215E-10 |
| 2 | 0 | 2.2289E-04 | -2.1013E-07 | 3.0607E-08 | -1.1483E-09 |
| 3 | 0 | 1.7319E-05 | 8.4165E-07 | -3.2329E-08 | -9.003E-10 |
| 4 | 0 | 1.1314E-05 | 1.9783E-06 | -7.5349E-08 | 1.9872E-10 |
| 9 | 0 | 4.4904E-05 | 2.4274E-07 | 1.3836E-09 | -4.4066E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38 | mm | 0.152 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.3 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 63.2 | mm | 0.253 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 30.1 | mm | 0.12 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.9 | mm | 0.272 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
