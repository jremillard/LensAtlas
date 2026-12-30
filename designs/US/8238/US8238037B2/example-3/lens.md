# Zoom lens, 13 elements, 4.03 to 60.4 mm, f/1.44 to 3

- lens: US8238037B2/example-3
- source: US8238037B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.03 to 60.4
- f_number: 1.44 to 3
- half_field_deg: 36.68 to 2.84
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Image pickup apparatus having zoom lens". It
has 13 elements and 3 aspheric surfaces. The focal length is 4.03 to 60.4 mm at f/1.44 to 3, with a
half field of 36.68 to 2.84 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d23 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.03 | 1.44 | 36.68 | 0.67 | 20.38 | 15.07 | 1.82 | 6.52 | 2.39 |
| 2 | 23.54 | 2.81 | 7.26 | 24 | 5.44 | 3.52 | 4.96 | 6.75 | 6.45 |
| 3 | 60.4 | 3 | 2.84 | 31.14 | 2.49 | 2.49 | 1.82 | 14.22 | 3.14 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.64 | 1.8 | 2.00069 / 25.5 | element 1 |
| 2 | 34.577 | 6.89 | 1.497 / 81.5 | element 2 |
| 3 | -812.948 | 0.2 | air |  |
| 4 | 34.217 | 4.19 | 1.6968 / 55.5 | element 3 |
| 5 | 144.255 | d5 | air |  |
| 6 | 122.143 | 1 | 1.6968 / 55.5 | element 4 |
| 7 | 12.086 | 2.31 | air |  |
| 8 | 35.693 | 0.8 | 1.6968 / 55.5 | element 5 |
| 9 | 8.726 | 3.65 | air |  |
| 10 | -66.571 | 0.8 | 1.7725 / 49.6 | element 6 |
| 11 | 27.287 | 0.68 | air |  |
| 12 | 15.678 | 1.89 | 1.92286 / 18.9 | element 7 |
| 13 | 42.596 | d13 | air |  |
| 14 | infinity | 0.7 | air |  |
| 15 | infinity | d15 | air |  |
| 16 | 12.052 | 3.48 | 1.85996 / 40.3 | element 8, asphere |
| 17 | -274.243 | 2.32 | air | asphere |
| 18 | 133.251 | 0.8 | 1.84666 / 23.9 | element 9 |
| 19 | 9.81 | 0.67 | air |  |
| 20 | 17.032 | 0.8 | 1.84666 / 23.9 | element 10 |
| 21 | 10.734 | 0 | air |  |
| 22 | 10.734 | 2.78 | 1.713 / 53.9 | element 11 |
| 23 | -57.402 | d23 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | 15.599 | 3 | 1.85996 / 40.3 | element 12, asphere |
| 26 | -28 | 0.7 | 1.92286 / 18.9 | element 13 |
| 27 | -348.934 | d27 | air |  |
| 28 | infinity | 2.38 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.63 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | -0.169151 | -1.86873E-05 | 4.64592E-08 | 4.26211E-11 |
| 17 | 377.584 | 3.91154E-05 | 0 | 0 |
| 25 | -1.0969 | 2.87914E-05 | 1.34795E-07 | -9.4775E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.03 | mm | 0.0161 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.59 | mm | 0.0224 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 23.54 | mm | 0.0942 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.65 | mm | 0.0386 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 60.4 | mm | 0.242 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.34 | mm | 0.0302 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
