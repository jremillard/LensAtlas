# Zoom lens, 6 elements, 4.342 to 12.017 mm, f/2.94 to 5.03

- lens: US8711488B2/example-5
- source: US8711488B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.342 to 12.017
- f_number: 2.94 to 5.03
- half_field_deg: 32.82 to 13.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Optical Logic Inc. from the patent "Zoom lens". It has 6 elements and 9 aspheric
surfaces. The focal length is 4.342 to 12.017 mm at f/2.94 to 5.03, with a half field of 32.82 to
13.12 degrees. The table gives 3 positions.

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
| 1 | 4.342 | 2.943 | 32.82 | 1.19 | 9.5 | 2.5 |
| 2 | 7.999 | 4.029 | 19.29 | 3.23 | 3.379 | 6.58 |
| 3 | 12.017 | 5.033 | 13.12 | 1.18 | 1.539 | 10.471 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.711 | 0.8 | 1.5247 / 56.2 | element 1, asphere |
| 2 | 7.45 | 3.2 | air | asphere |
| 3 | infinity | 7.8 | 1.84666 / 23.8 |  |
| 4 | infinity | d4 | air |  |
| 5 | -24.818 | 0.7 | 1.59201 / 67 | element 2, asphere |
| 6 | 8.093 | 0.5 | air | asphere |
| 7 | 9.649 | 1.2 | 1.6209 / 24 | element 3 |
| 8 | 16.45 | d8 | air |  |
| 9 | infinity | 0.13 | air | stop |
| 10 | 3.097 | 2 | 1.497 / 81.6 | element 4, asphere |
| 11 | -12.858 | 0.0288 | air |  |
| 12 | 7.514 | 0.65 | 1.585 / 29 | element 5, asphere |
| 13 | 3.354 | d13 | air | asphere |
| 14 | -19.36 | 1.13 | 1.5247 / 56.2 | element 6, asphere |
| 15 | -12.429 | 0.4 | air | asphere |
| 16 | infinity | 0.4 | 1.51633 / 64.1 |  |
| 17 | infinity | 5.3186 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.163775 | 9.937235E-05 | -3.248547E-06 | 5.6472E-08 | -1.959847E-10 | 0 | 0 | 0 |
| 2 | -0.09452414 | 9.470215E-05 | 1.178253E-06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 4.252497 | -1.051598E-04 | -1.515E-05 | -6.622635E-07 | -1.677425E-08 | 1.845039E-10 | 0 | 0 |
| 6 | -0.3537139 | -1.445196E-04 | -2.129121E-06 | 1.644866E-07 | 1.162461E-08 | 0 | 0 | 0 |
| 10 | -0.7167749 | 1.512412E-03 | 3.603297E-05 | 0 | 0 | 0 | 0 | 0 |
| 12 | -2.704508 | -2.074347E-04 | -6.190862E-05 | -1.491898E-05 | -3.398433E-06 | 0 | 0 | 0 |
| 13 | 0.9074216 | 1.917555E-03 | 3.178066E-04 | 1.091077E-05 | -4.411835E-06 | -3.422084E-06 | -1.14536E-06 | 3.333784E-07 |
| 14 | -36.12189 | -2.213052E-03 | 8.538079E-05 | 0 | 0 | 0 | 0 | 0 |
| 15 | -43.16267 | -2.753232E-03 | 4.283014E-05 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.342 | mm | 0.0174 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 5.982 | mm | 0.0239 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 7.999 | mm | 0.032 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.982 | mm | 0.0239 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 12.017 | mm | 0.0481 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.982 | mm | 0.0239 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 6.02337). The
  printed value is one number for all three positions; at position 2 the paraxial focus lies 0.04 mm
  behind the image plane, within the depth of focus of about 0.08 mm at f/4. The printed spaces add
  up to the same length as at the other positions.
