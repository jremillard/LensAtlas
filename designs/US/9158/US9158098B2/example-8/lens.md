# Zoom lens, 14 elements, 4.55 to 174.87 mm, f/3.88 to 6.83

- lens: US9158098B2/example-8
- source: US9158098B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 174.87
- f_number: 3.88 to 6.83
- half_field_deg: 42.55 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and zoom lens used in
image pickup apparatus". It has 14 elements and 8 aspheric surfaces. The focal length is 4.55 to
174.87 mm at f/3.88 to 6.83, with a half field of 42.55 to 1.35 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d14 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.88 | 42.55 | 0.45 | 17.04 | 1.62 | 2.94 | 7.65 |
| 2 | 28.21 | 5 | 8.05 | 20.15 | 6.31 | 15 | 3.71 | 3.64 |
| 3 | 174.87 | 6.83 | 1.35 | 29.59 | 0.5 | 10.46 | 25.88 | 1.4 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.797 | 1 | 1.91082 / 35.25 | element 1 |
| 2 | 36.937 | 0.14 | air |  |
| 3 | 38.956 | 2.99 | 1.497 / 81.54 | element 2 |
| 4 | -2000 | 0.1 | air |  |
| 5 | 34.3 | 3.03 | 1.43875 / 94.93 | element 3 |
| 6 | 330.561 | 0.1 | air |  |
| 7 | 29.129 | 2.95 | 1.43875 / 94.93 | element 4 |
| 8 | 127.943 | d8 | air |  |
| 9 | -29.431 | 0.4 | 1.864 / 40.58 | element 5, asphere |
| 10 | 7.934 | 2.13 | air | asphere |
| 11 | -9.728 | 0.45 | 1.72916 / 54.68 | element 6 |
| 12 | 18.262 | 0.54 | air |  |
| 13 | 21.117 | 1.44 | 1.94595 / 17.98 | element 7 |
| 14 | -38.768 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 6.776 | 2.61 | 1.58313 / 59.46 | element 8, asphere |
| 17 | -26.062 | 0.9 | air | asphere |
| 18 | 31.424 | 0.8 | 1.91082 / 35.25 | element 9 |
| 19 | 5.051 | 2.86 | 1.48749 / 70.23 | element 10 |
| 20 | -14.05 | d20 | air | asphere |
| 21 | infinity | 0.4 | 1.497 / 81.54 | element 11 |
| 22 | 8.768 | 0.11 | air |  |
| 23 | 9.3 | 0.44 | 1.51633 / 64.14 | element 12 |
| 24 | 13.721 | d24 | air | asphere |
| 25 | 21.004 | 1.76 | 1.4971 / 81.56 | element 13, asphere |
| 26 | -11.279 | 0.12 | air | asphere |
| 27 | -21.3 | 0.36 | 1.8044 / 39.59 | element 14 |
| 28 | -34.36 | d28 | air |  |
| 29 | infinity | 1 | 1.51633 / 64.14 |  |
| 30 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 4.76328E-04 | -4.27053E-06 | -2.38538E-08 | 1.2232E-09 |
| 10 | 0 | 3.12905E-04 | 8.26113E-06 | -5.12817E-07 | 4.04E-08 |
| 16 | 0 | -3.3161E-04 | -1.54498E-06 | -1.23895E-07 | 3.08278E-09 |
| 17 | 0 | 2.55408E-04 | -2.20119E-06 | 6.28543E-08 | 2.2943E-09 |
| 20 | 0 | -1.17194E-04 | -2.80936E-06 | -1.04559E-07 | -1.75334E-08 |
| 24 | 0 | -3.05045E-05 | 6.39706E-06 | -4.80035E-07 | 2.54192E-08 |
| 25 | 0 | -1.73738E-04 | 2.4105E-05 | -8.73902E-07 | 2.56806E-08 |
| 26 | 0 | 1.13879E-04 | 2.90597E-05 | -1.20098E-06 | 2.77084E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 28.21 | mm | 0.113 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 174.87 | mm | 0.699 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 174.092). The
  patent means something else, or the number was misread.
