# Zoom lens, 8 elements, 6.62 to 31.89 mm, f/3.92 to 6

- lens: US7576927B2/example-6
- source: US7576927B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.89
- f_number: 3.92 to 6
- half_field_deg: 31.575 to 6.905
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 8 elements and 5 aspheric surfaces. The focal length is 6.62 to
31.89 mm at f/3.92 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.92 | 31.575 | 0.73 | 15.64 | 3.95 | 4.19 |
| 2 | 14.37 | 5.05 | 14.67 | 5.82 | 8.03 | 8.3 | 5.74 |
| 3 | 31.89 | 6 | 6.905 | 11.62 | 1.77 | 13.29 | 8.29 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.609 | 3.26 | 1.497 / 81.54 | element 1, asphere |
| 2 | -48.382 | d2 | air | asphere |
| 3 | -20.525 | 0.75 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.299 | 1.53 | air | asphere |
| 5 | 8.878 | 1.7 | 1.92286 / 18.9 | element 3 |
| 6 | 15.03 | d6 | air |  |
| 7 | infinity | -0.2 | air | stop |
| 8 | 6.91 | 1.3 | 1.7432 / 49.34 | element 4, asphere |
| 9 | -48.33 | 0.62 | air |  |
| 10 | 6.353 | 1.98 | 1.51742 / 52.43 | element 5 |
| 11 | 10.77 | 0.01 | 1.56384 / 60.67 | element 6 |
| 12 | 10.77 | 0.5 | 1.92286 / 18.9 | element 7 |
| 13 | 3.87 | d13 | air |  |
| 14 | 13.758 | 2.1 | 1.7204 / 35.95 | element 8 |
| 15 | -90.822 | d15 | air |  |
| 16 | infinity | 0.81 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.57 | air |  |
| 18 | infinity | 0.47 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.46 | -7.11455E-05 | 9.92243E-07 | -2.57596E-08 | 2.75332E-10 |
| 2 | -75.251 | -6.96671E-05 | 3.92426E-06 | -7.28205E-08 | 1.0113E-09 |
| 3 | 1.78 | 4.48246E-04 | -5.92149E-06 | -8.87324E-09 | 7.59263E-10 |
| 4 | -0.71 | 4.31579E-04 | 1.04177E-05 | -1.68802E-07 | -8.56841E-09 |
| 8 | -0.629 | -2.25414E-04 | 5.08977E-05 | -1.23925E-05 | 1.04393E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 14.37 | mm | 0.0575 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 31.89 | mm | 0.128 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
