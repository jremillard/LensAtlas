# Zoom lens, 14 elements, 18.17 to 85.54 mm, f/2.1 to 6

- lens: US10031323B2/example-5
- source: US10031323B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.17 to 85.54
- f_number: 2.1 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 4 aspheric surfaces. The focal length is 18.17 to 85.54
mm at f/2.1 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d20 | d22 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 18.17 | 2.1 | not given | 2.15 | 24.96 | 9.81 | 1.75 | 0.87 | 9.878451 |
| 2 | 40.6 | 5 | not given | 15.95 | 12.47 | 7.39 | 3.23 | 2.74 | 17.584531 |
| 3 | 85.54 | 6 | not given | 24.55 | 2.96 | 11.22 | 3.35 | 0.87 | 27.023434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.867 | 2 | 1.84666 / 23.8 | element 1 |
| 2 | 33.933 | 7.29 | 1.497 / 81.5 | element 2 |
| 3 | 100.405 | 0.15 | air |  |
| 4 | 45.199 | 4.53 | 1.60311 / 60.6 | element 3 |
| 5 | 203.79 | d5 | air |  |
| 6 | 157.168 | 1.2 | 1.883 / 40.8 | element 4 |
| 7 | 13.08 | 6.61 | air |  |
| 8 | -43.2 | 0.9 | 1.83481 / 42.7 | element 5 |
| 9 | 54.584 | 0.12 | air |  |
| 10 | 28.087 | 3.05 | 1.92286 / 18.9 | element 6 |
| 11 | 512.023 | d11 | air | asphere |
| 12 | 22.101 | 3.03 | 1.70154 / 41.2 | element 7, asphere |
| 13 | 111.773 | 0.12 | air |  |
| 14 | 18.689 | 5.81 | 1.48749 / 70.2 | element 8, asphere |
| 15 | -50.93 | 0.12 | air |  |
| 16 | 34.404 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 12.329 | 0.91 | air |  |
| 18 | 16.867 | 3 | 1.56907 / 71.3 | element 10 |
| 19 | 70.034 | 1.15 | air |  |
| 20 | infinity | d20 | air | stop |
| 21 | -76.632 | 2.7 | 1.71736 / 29.5 | element 11 |
| 22 | -26.085 | d22 | air |  |
| 23 | -15.929 | 0.7 | 1.744 / 44.8 | element 12 |
| 24 | -123.397 | d24 | air |  |
| 25 | 18.527 | 5.09 | 1.51633 / 64.1 | element 13, asphere |
| 26 | -5421.636 | 0.52 | 1.6779 / 55.3 | element 14 |
| 27 | 42.435 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | 2.7799E-06 | 5.01516E-09 | 5.35699E-11 | -5.29843E-13 |
| 12 | -2.15051 | -8.65229E-06 | -1.02248E-07 | 6.50805E-11 | 0 |
| 14 | -0.0558052 | 1.57142E-05 | 1.54307E-07 | -5.37125E-10 | 0 |
| 25 | 0 | -4.07886E-05 | 9.48193E-08 | -4.32267E-10 | -6.16086E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.17 | mm | 0.0727 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.92 | mm | 0.0397 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 40.6 | mm | 0.162 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 17.64 | mm | 0.0706 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 85.54 | mm | 0.342 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 27.15 | mm | 0.109 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 9.87845),
  `bf_3` (calculated 27.0234). The patent means something else, or the number was misread.
