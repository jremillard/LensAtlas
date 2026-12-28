# Zoom lens, 11 elements, 5.16 to 24.3 mm, f/4 to 6

- lens: US8199412B2/example-4
- source: US8199412B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.16 to 24.3
- f_number: 4 to 6
- half_field_deg: 37.52 to 8.63
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 11 elements and 8 aspheric surfaces. The focal length is 5.16 to 24.3 mm at f/4
to 6, with a half field of 37.52 to 8.63 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.16 | 4 | 37.515 | 1.07 | 6.37 | 8.08 | 2.3 | 2.9 |
| 2 | 6.94 | 4.7 | 29.37 | 2.14 | 5.3 | 6.66 | 4.26 | 2.36 |
| 3 | 10.71 | 5.48 | 18.785 | 4.19 | 3.25 | 5.15 | 5.16 | 2.97 |
| 4 | 17.03 | 4.76 | 12.04 | 5.86 | 1.56 | 3.08 | 7.26 | 2.94 |
| 5 | 24.3 | 6 | 8.635 | 6.74 | 0.74 | 0.74 | 8.91 | 3.62 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.098 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 11.134 | 2.62 | air |  |
| 3 | infinity | 8.15 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.428 | 2.75 | 1.6935 / 53.21 | element 2, asphere |
| 6 | -12.285 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -16.262 | 0.7 | 1.8061 / 40.92 | element 3, asphere |
| 9 | 51.613 | 0.61 | air | asphere |
| 10 | -13.276 | 1.72 | 1.92286 / 20.88 | element 4 |
| 11 | -6.477 | 0.48 | 1.816 / 46.62 | element 5 |
| 12 | 45.774 | d12 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 6.941 | 3.29 | 1.497 / 81.54 | element 6, asphere |
| 15 | -11.82 | 0.2 | air | asphere |
| 16 | 10.707 | 2.95 | 1.497 / 81.54 | element 7 |
| 17 | -30.181 | 0.5 | 1.72916 / 54.68 | element 8 |
| 18 | 24.007 | 0.59 | air |  |
| 19 | 8.282 | 0.5 | 2.00069 / 25.46 | element 9 |
| 20 | 3.684 | 1.96 | 1.58913 / 61.14 | element 10 |
| 21 | 4.711 | d21 | air |  |
| 22 | 22.945 | 1.37 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -50.722 | d23 | air | asphere |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.48617E-05 | -5.42504E-07 | -3.18389E-08 | -2.99503E-11 |
| 6 | 0.103 | 1.88581E-04 | -1.3491E-06 | -2.36497E-09 | -1.94675E-10 |
| 8 | 0 | -2.35584E-04 | -1.32204E-05 | 3.15896E-06 | -2.25399E-07 |
| 9 | 0 | -5.1306E-04 | 4.01716E-06 | 2.45377E-06 | -3.34588E-07 |
| 14 | 0 | -5.82384E-04 | 1.18291E-05 | -2.42737E-07 | 2.48438E-09 |
| 15 | 0 | 2.34088E-04 | 1.27093E-05 | -1.78669E-08 | 0 |
| 22 | 0 | -3.26238E-04 | -2.47744E-05 | 1.11619E-06 | 6.14421E-08 |
| 23 | 0 | -4.45339E-04 | -3.24082E-05 | 9.78994E-07 | 8.53031E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.16 | mm | 0.0206 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 37.515 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 6.94 | mm | 0.0278 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 10.71 | mm | 0.0428 | printed | TABLE-US-00004 or the text next to it |
| f_4 | focal length | position 4 | 17.03 | mm | 0.0681 | printed | TABLE-US-00004 or the text next to it |
| f_5 | focal length | position 5 | 24.3 | mm | 0.0972 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih_1` (calculated 3.43705): the printed height may be that of the image
  sensor, or a rounded field angle.
