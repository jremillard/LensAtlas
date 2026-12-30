# Zoom lens, 13 elements, 5.1 to 48.87 mm, f/3.87 to 6.79

- lens: US8427757B2/example-5
- source: US8427757B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 48.87
- f_number: 3.87 to 6.79
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 8 aspheric surfaces. The focal length is 5.1 to 48.87 mm at f/3.87 to 6.79. The table gives 3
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

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.87 | not given | 1 | 14.97 | 7.13 | 4.1 | 5.4 |
| 2 | 15.52 | 5.64 | not given | 9.5 | 6.47 | 3.12 | 8.12 | 5.39 |
| 3 | 48.87 | 6.79 | not given | 15.49 | 0.48 | 2.64 | 8.53 | 5.46 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.339 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 14.668 | 2.4 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | 442.709 | 1.66 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -24.005 | 0.2 | air | asphere |
| 7 | 15.589 | 2.82 | 1.497 / 81.54 | element 3, asphere |
| 8 | -38.264 | d8 | air |  |
| 9 | -8.027 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.214 | 0.5 | air | asphere |
| 11 | 15.694 | 2.11 | 1.94595 / 17.98 | element 5 |
| 12 | -7.437 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 17.189 | d13 | air |  |
| 14 | 9.826 | 1.6 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -84.216 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 14.854 | 3.21 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.742 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -9.004 | d19 | air |  |
| 20 | 39077.058 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.115 | 2.7 | 1.51633 / 64.14 | element 11 |
| 22 | 3241.397 | d22 | air |  |
| 23 | 186514.225 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 16.119 | 2.47 | 2.00178 / 19.32 | element 13 |
| 25 | -15.06 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 1.67654E-09 | 6.17353E-08 | 2.62787E-10 |
| 6 | 0 | -5.16768E-06 | -3.96354E-08 | 5.48982E-10 |
| 7 | 0 | -1.88077E-05 | -1.66305E-07 | -1.97775E-11 |
| 9 | -0.069 | 9.27949E-04 | 1.89285E-05 | -1.11075E-06 |
| 10 | 0 | -1.45359E-04 | 3.54873E-05 | -1.39886E-06 |
| 14 | 1.878 | -4.16168E-04 | -1.07836E-05 | 1.49279E-07 |
| 15 | 11.259 | 1.79543E-05 | -7.76624E-06 | 4.49549E-07 |
| 17 | -2.122 | -2.0534E-04 | 2.36881E-08 | 2.64529E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 15.52 | mm | 0.0621 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 48.87 | mm | 0.195 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.6061). The
  patent means something else, or the number was misread.
