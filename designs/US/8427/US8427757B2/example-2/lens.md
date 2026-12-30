# Zoom lens, 13 elements, 5.11 to 48.86 mm, f/3.87 to 6.79

- lens: US8427757B2/example-2
- source: US8427757B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 48.86
- f_number: 3.87 to 6.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 8 aspheric surfaces. The focal length is 5.11 to 48.86 mm at f/3.87 to 6.79. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 16 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.87 | not given | 1 | 15.06 | 6.97 | 4.13 |
| 2 | 15.59 | 5.66 | not given | 9.54 | 6.52 | 3.01 | 8.09 |
| 3 | 48.86 | 6.79 | not given | 15.58 | 0.48 | 2.64 | 8.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.044 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 14.655 | 2.4 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | 440.266 | 1.66 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -24.067 | 0.2 | air | asphere |
| 7 | 15.643 | 2.82 | 1.497 / 81.54 | element 3, asphere |
| 8 | -38.441 | d8 | air |  |
| 9 | -8.106 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.366 | 0.5 | air | asphere |
| 11 | 15.799 | 2.11 | 1.94595 / 17.98 | element 5 |
| 12 | -7.459 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 17.002 | d13 | air |  |
| 14 | 9.828 | 1.59 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -84.989 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 14.941 | 3.19 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.741 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -9.027 | d19 | air |  |
| 20 | 37844.005 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.119 | 2.71 | 1.51633 / 64.14 | element 11 |
| 22 | 2300.054 | 5.44 | air |  |
| 23 | 195576.211 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 15.551 | 2.43 | 2.00178 / 19.32 | element 13 |
| 25 | -15.191 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -7.29349E-09 | 5.92276E-08 | 3.58975E-10 |
| 6 | 0 | -5.02229E-06 | -4.64566E-08 | 5.60501E-10 |
| 7 | 0 | -1.79535E-05 | -1.70267E-07 | -1.34058E-10 |
| 9 | -0.062 | 8.77765E-04 | 2.30116E-05 | -1.30857E-06 |
| 10 | 0 | -1.60869E-04 | 3.94832E-05 | -1.67268E-06 |
| 14 | 1.855 | -4.07126E-04 | -1.01307E-05 | 1.38015E-07 |
| 15 | 11.561 | 2.15113E-05 | -7.05366E-06 | 4.26788E-07 |
| 17 | -2.147 | -2.026E-04 | 2.99789E-07 | 2.60322E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 15.59 | mm | 0.0624 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 48.86 | mm | 0.195 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 48.6169). The
  patent means something else, or the number was misread.
