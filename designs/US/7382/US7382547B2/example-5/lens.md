# Zoom lens, 7 elements, 8.14 to 23.36 mm, f/1.86 to 3.85

- lens: US7382547B2/example-5
- source: US7382547B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.14 to 23.36
- f_number: 1.86 to 3.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system". It has 7 elements and 9
aspheric surfaces. The focal length is 8.14 to 23.36 mm at f/1.86 to 3.85. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14 | 1.86 | not given | 20.73 | 3.37 | 1.25 | 3.21 |
| 2 | 13.82 | 2.42 | not given | 8.82 | 4.61 | 6.45 | 1.29 |
| 3 | 23.36 | 3.85 | not given | 6.35 | 17.03 | 4.81 | 0.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -22.732 | 0.9 | 1.43875 / 94.93 | element 1, asphere |
| 2 | 14.93 | d2 | air | asphere |
| 3 | 13.675 | 2.22 | 1.7432 / 49.34 | element 2, asphere |
| 4 | -35.635 | 0.1 | air | asphere |
| 5 | 6.567 | 2.89 | 1.8061 / 40.92 | element 3, asphere |
| 6 | 36.857 | 0.5 | 2.00069 / 25.46 | element 4 |
| 7 | 4.934 | 1.72 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -8.94 | 0.8 | 1.92286 / 18.9 | element 5 |
| 10 | -16.369 | 0.18 | air |  |
| 11 | 45.839 | 2.55 | 1.8061 / 40.92 | element 6, asphere |
| 12 | -11.2 | d12 | air | asphere |
| 13 | -10.49 | 1 | 1.52542 / 55.78 | element 7, asphere |
| 14 | -7.694 | d14 | air | asphere |
| 15 | infinity | 0.74 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.49 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.515 | 3.92602E-05 | -1.48623E-08 | 0 | 1.85395E-12 |
| 2 | -2.154 | 5.13992E-05 | -9.41584E-08 | 5.04242E-09 | 0 |
| 3 | -0.175 | -7.40812E-06 | -3.5608E-07 | -2.19131E-08 | -7.65694E-11 |
| 4 | -17.795 | -1.27019E-05 | -4.94424E-07 | -7.21058E-09 | -1.04401E-11 |
| 5 | 0.19 | -1.08305E-04 | -2.85168E-06 | -4.27801E-08 | -1.9259E-09 |
| 11 | -11.837 | -1.75086E-04 | -2.27012E-06 | -3.09026E-07 | 0 |
| 12 | -0.838 | -6.93379E-05 | -6.51775E-06 | -5.91578E-08 | -3.0257E-09 |
| 13 | -2.977 | -1.09868E-03 | 5.00073E-05 | 0 | 0 |
| 14 | 0 | 0 | 4.46816E-05 | 1.02875E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.14 | mm | 0.0326 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.82 | mm | 0.0553 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 23.36 | mm | 0.0934 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
