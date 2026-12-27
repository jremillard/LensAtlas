# Zoom lens, 9 elements, 5.1 to 49.16 mm, f/3.21 to 6

- lens: US7885013B2/example-11
- source: US7885013B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 49.16
- f_number: 3.21 to 6
- half_field_deg: 40.35 to 4.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 7 aspheric surfaces. The focal length is 5.1 to 49.16 mm at f/3.21
to 6, with a half field of 40.35 to 4.51 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d14 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.21 | 40.35 | 0.18 | 16.12 | 2.71 | 4.21 |
| 2 | 8.85 | 4.14 | 23.595 | 3.4 | 12.18 | 8 | 3.45 |
| 3 | 15.85 | 4.88 | 13.47 | 8.39 | 8.48 | 11.47 | 3.82 |
| 4 | 28.27 | 5.58 | 7.74 | 12.86 | 5.59 | 14.8 | 3.48 |
| 5 | 49.16 | 6 | 4.515 | 16.21 | 1.72 | 16.62 | 3.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.15 | 0.8 | 2.10225 / 16.79 | element 1 |
| 2 | 18.554 | 3.5 | 1.6935 / 53.21 | element 2 |
| 3 | -123.339 | d3 | air | asphere |
| 4 | -90.927 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 7.048 | 2.48 | air | asphere |
| 6 | -1266.286 | 1.64 | 2.10225 / 16.79 | element 4 |
| 7 | -20.159 | 0.8 | 1.83481 / 42.71 | element 5 |
| 8 | 45.98 | d8 | air | asphere |
| 9 | infinity | 0.3 | air | stop |
| 10 | 5.509 | 2.74 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -20.746 | 0.02 | air | asphere |
| 12 | 5.15 | 1.46 | 1.497 / 81.54 | element 7 |
| 13 | 21.65 | 0.4 | 2.0033 / 28.27 | element 8 |
| 14 | 3.456 | d14 | air |  |
| 15 | 46.848 | 3.28 | 1.76802 / 49.24 | element 9, asphere |
| 16 | -14.048 | 0 | air |  |
| 17 | infinity | d17 | air |  |
| 18 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 19 | infinity | 0.5 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 9.42966E-06 | -1.39631E-09 | -1.8325E-10 | 1.0925E-12 |
| 4 | 0 | 1.82511E-05 | 1.01175E-07 | -2.98947E-09 | 0 |
| 5 | 0.42 | 5.25802E-05 | 6.14527E-06 | -3.73155E-07 | 9.45056E-09 |
| 8 | 0 | -3.62054E-04 | 1.24874E-07 | -1.06766E-07 | -2.94196E-09 |
| 10 | 0 | -5.73729E-04 | -4.44838E-06 | -2.33375E-06 | 1.73331E-07 |
| 11 | 0 | 3.93312E-04 | 3.45965E-06 | -3.57062E-06 | 3.52884E-07 |
| 15 | 0 | 4.5165E-05 | -3.0579E-06 | 5.10869E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.67 | mm | 0.0227 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 8.85 | mm | 0.0354 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.91 | mm | 0.0196 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 15.85 | mm | 0.0634 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.27 | mm | 0.0211 | printed | TABLE-US-00011 or the text next to it |
| f_4 | focal length | position 4 | 28.27 | mm | 0.113 | printed | TABLE-US-00011 or the text next to it |
| bf_4 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 4 | 4.94 | mm | 0.0198 | printed | TABLE-US-00011 or the text next to it |
| f_5 | focal length | position 5 | 49.16 | mm | 0.197 | printed | TABLE-US-00011 or the text next to it |
| bf_5 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 5 | 4.67 | mm | 0.0246 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_2`
  (calculated 4.8902), `bf_3` (calculated 5.2478), `bf_4` (calculated 4.90342), `bf_5` (calculated
  4.63515). The patent means something else, or the number was misread.
