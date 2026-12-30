# Zoom lens, 11 elements, 6.055 to 29.96 mm, f/3.95 to 4.56

- lens: US8446678B2/example-7
- source: US8446678B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.055 to 29.96
- f_number: 3.95 to 4.56
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 11 elements and 7 aspheric surfaces. The focal
length is 6.055 to 29.96 mm at f/3.95 to 4.56. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 14 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.05519 | 3.95 | not given | 0.59892 | 9.68983 | 6.29785 | 3.9918 |
| 2 | 13.53459 | 4.1928 | not given | 5.4578 | 4.83359 | 3.8781 | 6.40883 |
| 3 | 29.95973 | 4.5607 | not given | 8.88569 | 1.40293 | 1.99695 | 8.29263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.4164 | 1 | 2.14352 / 17.77 | element 1 |
| 2 | 12.3685 | 2.1 | air |  |
| 3 | infinity | 9.6 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.0161 | 2.8 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -31.4829 | d6 | air |  |
| 7 | -77.7833 | 0.5 | 1.804 / 46.57 | element 3 |
| 8 | 9.2558 | 0.6 | air |  |
| 9 | -24.7186 | 0.5 | 1.788 / 47.37 | element 4 |
| 10 | 14.6147 | 0.4 | air |  |
| 11 | -59.5793 | 0.5 | 1.63494 / 23.2 | element 5, asphere |
| 12 | -5.705 | 0.5 | 1.7432 / 49.34 | element 6, asphere |
| 13 | 113.3954 | d13 | air | asphere |
| 14 | infinity | 0.8 | air | stop |
| 15 | 10.2399 | 1.5 | 1.51633 / 64.14 | element 7, asphere |
| 16 | -21.7225 | d16 | air |  |
| 17 | 20.7012 | 1.8 | 1.7432 / 49.34 | element 8, asphere |
| 18 | -10.166 | 0.5 | 1.8081 / 22.76 | element 9 |
| 19 | -15.5823 | d19 | air |  |
| 20 | -27.6698 | 0.6 | 2.14352 / 17.77 | element 10 |
| 21 | 14.3453 | 6.852 | air |  |
| 22 | 7.6257 | 2.5 | 1.5254 / 56.25 | element 11, asphere |
| 23 | -356.4985 | 2.5662 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.799 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.121 | -8.5962E-05 | -3.3992E-07 | -4.2756E-09 |
| 11 | -0.3051 | -9.0483E-04 | -2.2287E-05 | 0 |
| 12 | 0.1584 | -6.6068E-04 | 1.8498E-04 | 0 |
| 13 | -0.3298 | -7.7051E-04 | 1.5196E-05 | 0 |
| 15 | 0.0634 | -2.6975E-04 | -4.711E-06 | 3.7159E-07 |
| 17 | -0.1076 | -2.4926E-04 | 1.4555E-06 | -1.1053E-07 |
| 22 | -0.0608 | 6.2948E-05 | -3.6443E-06 | -2.5577E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05519 | mm | 0.0242 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 57.9956 | mm | 0.232 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 13.53459 | mm | 0.0541 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 57.9972 | mm | 0.232 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 29.95973 | mm | 0.12 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 57.9957 | mm | 0.232 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 4.16505),
  `bf_2` (calculated 4.16667), `bf_3` (calculated 4.16536). The patent means something else, or the
  number was misread.
