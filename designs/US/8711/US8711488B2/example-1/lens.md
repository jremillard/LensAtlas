# Zoom lens, 7 elements, 3.899 to 10.924 mm, f/2.89 to 5.21

- lens: US8711488B2/example-1
- source: US8711488B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.899 to 10.924
- f_number: 2.89 to 5.21
- half_field_deg: 29.99 to 11.64
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 7 elements and 9 aspheric
surfaces. The focal length is 3.899 to 10.924 mm at f/2.89 to 5.21, with a half field of 29.99 to
11.64 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 |
|---|---|---|---|---|---|---|
| 1 | 3.899 | 2.886 | 29.99 | 0.95 | 7.6 | 2 |
| 2 | 7.199 | 4.029 | 17.36 | 2.603 | 2.687 | 5.26 |
| 3 | 10.924 | 5.21 | 11.64 | 0.96 | 1.229 | 8.361 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.237 | 0.7 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 5.737 | 1.5 | air | asphere |
| 3 | infinity | 1.2 | 1.84666 / 23.8 | element 2 |
| 4 | -75 | d4 | air |  |
| 5 | 17.685 | 1 | 1.6209 / 24 | element 3, asphere |
| 6 | -33.575 | 0.33 | air | asphere |
| 7 | -5.948 | 0.5 | 1.62 / 62.2 | element 4 |
| 8 | 25.102 | d8 | air |  |
| 9 | infinity | 0.104 | air | stop |
| 10 | 2.426 | 1.6 | 1.497 / 81.6 | element 5, asphere |
| 11 | -8.84 | 0.1 | air | asphere |
| 12 | 7.012 | 0.52 | 1.585 / 29 | element 6, asphere |
| 13 | 2.678 | d13 | air | asphere |
| 14 | -9.7 | 0.9 | 1.5247 / 56.2 | element 7 |
| 15 | -5.501 | 0.32 | air | asphere |
| 16 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 17 | infinity | 3.697 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.326989 | -1.485115E-04 | 1.764811E-05 | 0 | 0 | 0 | 0 | 0 |
| 2 | -1.139682 | 6.962799E-05 | 3.917991E-05 | 0 | 0 | 0 | 0 | 0 |
| 5 | -37.36785 | -1.871094E-03 | -1.483507E-04 | 0 | 0 | 0 | 0 | 0 |
| 6 | 63.4419 | -3.331952E-03 | -4.11824E-05 | 0 | 0 | 0 | 0 | 0 |
| 10 | -0.7662455 | 2.361634E-03 | 2.225963E-04 | 0 | 0 | 0 | 0 | 0 |
| 11 | -1.866194 | 3.997106E-04 | 1.382619E-04 | 0 | 0 | 0 | 0 | 0 |
| 12 | -2.711727 | -4.938584E-04 | -2.533721E-04 | -1.007973E-04 | -4.268523E-05 | 0 | 0 | 0 |
| 13 | 0.9378494 | 4.240434E-03 | 1.138424E-03 | -7.430571E-05 | -1.687414E-04 | -1.010466E-04 | -2.258784E-05 | 3.513228E-05 |
| 15 | -4.067028 | -3.05735E-03 | 5.2586E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.899 | mm | 0.0156 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.215 | mm | 0.0169 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 7.199 | mm | 0.0288 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 4.215 | mm | 0.0169 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 10.924 | mm | 0.0437 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 4.215 | mm | 0.0169 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
