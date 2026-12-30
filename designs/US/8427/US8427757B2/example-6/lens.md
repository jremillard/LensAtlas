# Zoom lens, 13 elements, 5.11 to 48.9 mm, f/3.86 to 6.78

- lens: US8427757B2/example-6
- source: US8427757B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.11 to 48.9
- f_number: 3.86 to 6.78
- half_field_deg: 40.77 to 4.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 13 elements
and 8 aspheric surfaces. The focal length is 5.11 to 48.9 mm at f/3.86 to 6.78, with a half field of
40.77 to 4.17 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.11 | 3.86 | 40.77 | 1 | 14.95 | 6.8 | 3.8 | 5.33 |
| 2 | 15.5 | 5.67 | 12.895 | 9.75 | 6.2 | 3.91 | 7.65 | 4.37 |
| 3 | 48.9 | 6.78 | 4.17 | 15.45 | 0.5 | 2.61 | 7.89 | 5.43 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 144.713 | 0.3 | 2.00069 / 25.46 | element 1 |
| 2 | 15.373 | 2.4 | air |  |
| 3 | infinity | 12 | 1.90366 / 31.32 |  |
| 4 | infinity | 0.21 | air |  |
| 5 | -519.667 | 1.55 | 1.7432 / 49.34 | element 2, asphere |
| 6 | -21.983 | 0.2 | air | asphere |
| 7 | 14.351 | 2.87 | 1.497 / 81.54 | element 3, asphere |
| 8 | -49.272 | d8 | air |  |
| 9 | -8.093 | 0.3 | 1.902 / 25.1 | element 4, asphere |
| 10 | 9.069 | 0.5 | air | asphere |
| 11 | 13.804 | 2.16 | 1.94595 / 17.98 | element 5 |
| 12 | -7.553 | 0.3 | 1.883 / 40.76 | element 6 |
| 13 | 15.001 | d13 | air |  |
| 14 | 10.069 | 1.59 | 1.61881 / 63.85 | element 7, asphere |
| 15 | -55.951 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 12.314 | 3.35 | 1.497 / 81.54 | element 8, asphere |
| 18 | -5.221 | 0.3 | 1.85026 / 32.27 | element 9 |
| 19 | -8.79 | d19 | air |  |
| 20 | -191.069 | 0.3 | 2.00069 / 25.46 | element 10 |
| 21 | 4.058 | 2.56 | 1.51633 / 64.14 | element 11 |
| 22 | 14.587 | d22 | air |  |
| 23 | 17.157 | 0.3 | 1.788 / 47.37 | element 12 |
| 24 | 8.163 | 3.15 | 2.00069 / 25.46 | element 13 |
| 25 | -22.988 | 0.2 | air |  |
| 26 | infinity | 0.5 | 1.5488 / 67 |  |
| 27 | infinity | 0.5 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 29 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 4.08365E-06 | 5.17406E-08 | 2.22417E-10 | 2.12705E-11 |
| 6 | 0 | -4.32928E-06 | -5.24774E-08 | 6.55711E-11 | 2.94461E-11 |
| 7 | 0 | -2.29882E-05 | -2.03046E-07 | 1.91331E-10 | 0 |
| 9 | -0.085 | 1.03582E-03 | -1.5751E-05 | 7.51298E-07 | 0 |
| 10 | 0 | 3.10614E-05 | -1.13333E-05 | 1.58328E-06 | 0 |
| 14 | 1.644 | -3.84939E-04 | -7.9187E-06 | 1.71326E-07 | 0 |
| 15 | 13.037 | -5.2715E-06 | -5.2382E-06 | 3.46276E-07 | 0 |
| 17 | 2.464 | -3.91665E-04 | 1.93076E-06 | 3.20533E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.11 | mm | 0.0204 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 15.5 | mm | 0.062 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 15.3967), `f_3`
  (calculated 48.4854). The patent means something else, or the number was misread.
