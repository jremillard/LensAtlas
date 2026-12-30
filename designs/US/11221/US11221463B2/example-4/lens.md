# Zoom lens, 14 elements, 8.16 to 25.1 mm, f/4.08

- lens: US11221463B2/example-4
- source: US11221463B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.16 to 25.1
- f_number: 4.08
- half_field_deg: 57.76 to 23.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 14 elements and 5 aspheric surfaces. The focal length is 8.16 to 25.1 mm at f/4.08,
with a half field of 57.76 to 23.21 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d11 | d21 |
|---|---|---|---|---|---|---|
| 1 | 8.16 | 4.08 | 57.755 | 25.7 | 24.17 | 1 |
| 2 | 14.31 | 4.08 | 38.44 | 8.88 | 10.63 | 14.5 |
| 3 | 25.1 | 4.08 | 23.215 | 1 | 3.16 | 36.59 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.44 | 2.4 | 1.62041 / 60.29 | element 1 |
| 2 | 19.413 | 4.75 | air |  |
| 3 | 23.802 | 2.5 | 1.7432 / 49.34 | element 2, asphere |
| 4 | 11.339 | 10.59 | air | asphere |
| 5 | -42.096 | 1.8 | 1.437 / 95.1 | element 3 |
| 6 | 32.639 | 3.5 | 1.90043 / 37.37 | element 4 |
| 7 | 553.332 | d7 | air |  |
| 8 | 40.29 | 5.2 | 1.51742 / 52.43 | element 5 |
| 9 | -24.934 | 0.79 | 1.883 / 40.76 | element 6 |
| 10 | -53.561 | 2.48 | 1.6727 / 32.1 | element 7 |
| 11 | -66.276 | d11 | air |  |
| 12 | infinity | 1.3 | air | stop |
| 13 | 15.943 | 6.42 | 1.497 / 81.54 | element 8, asphere |
| 14 | 74.951 | 1.34 | air | asphere |
| 15 | 63.454 | 4.46 | 1.43875 / 94.66 | element 9 |
| 16 | -35.059 | 2.1 | air |  |
| 17 | -133.251 | 0.9 | 1.8061 / 40.92 | element 10 |
| 18 | 12.685 | 3.51 | 1.497 / 81.61 | element 11 |
| 19 | 39.061 | 0.37 | air |  |
| 20 | 74.973 | 1.89 | 1.54072 / 47.23 | element 12 |
| 21 | -34.464 | d21 | air |  |
| 22 | 127.093 | 4.8 | 1.4971 / 81.56 | element 13 |
| 23 | -24.428 | 1 | air | asphere |
| 24 | -221.454 | 1.5 | 2.001 / 29.13 | element 14 |
| 25 | 132.974 | 15.18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -0.807 | -2.13045E-05 | 1.44917E-09 | -4.08669E-11 |
| 4 | -0.807 | -3.51603E-05 | -8.26694E-08 | -1.63473E-12 |
| 13 | 0 | 1.56311E-06 | 5.54635E-08 | -2.04426E-13 |
| 14 | 0 | 5.55568E-05 | 1.28892E-07 | 3.47776E-10 |
| 23 | 0 | 1.12361E-05 | -1.3808E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.16 | mm | 0.0326 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 57.755 deg, position 1 | 11.15 | mm | 0.223 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 14.31 | mm | 0.0572 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 25.1 | mm | 0.1 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 9.08578). The
  patent means something else, or the number was misread.
