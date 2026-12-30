# Zoom lens, 11 elements, 5.14 to 24.51 mm, f/4 to 6

- lens: US8243183B2/example-12
- source: US8243183B2
- example: Example 12, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 24.51
- f_number: 4 to 6
- half_field_deg: 41.23 to 8.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 7 aspheric surfaces. The focal length is 5.14 to 24.51 mm at f/4 to 6, with a half field of
41.23 to 8.58 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.14 | 4 | 41.23 | 1.12 | 8.16 | 8.77 | 2.52 | 3.1 |
| 2 | 10.96 | 4.98 | 18.255 | 5.81 | 3.47 | 6.15 | 4.54 | 3.7 |
| 3 | 24.51 | 6 | 8.58 | 8.48 | 0.8 | 0.8 | 10.02 | 3.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.373 | 0.7 | 2.00069 / 25.46 | element 1 |
| 2 | 10.1 | 2.7 | air |  |
| 3 | infinity | 8.2 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 16.111 | 2.7 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -12.76 | -0.5 | air | asphere |
| 7 | infinity | d7 | air |  |
| 8 | -11.018 | 0.7 | 1.8208 / 42.71 | element 3, asphere |
| 9 | 17.781 | 0.56 | air | asphere |
| 10 | -586.373 | 1.92 | 1.92286 / 20.88 | element 4 |
| 11 | -9.788 | 0.51 | 1.883 / 40.76 | element 5 |
| 12 | 1453.722 | d12 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 6.812 | 2.93 | 1.497 / 81.54 | element 6, asphere |
| 15 | -10.462 | 0.2 | air | asphere |
| 16 | 12.605 | 3.1 | 1.497 / 81.54 | element 7 |
| 17 | -9.49 | 0.51 | 1.57501 / 41.5 | element 8 |
| 18 | 14.908 | 0.59 | air |  |
| 19 | 15.291 | 0.5 | 1.90366 / 31.32 | element 9 |
| 20 | 4.2 | 2.02 | 1.48749 / 70.23 | element 10 |
| 21 | 5.698 | d21 | air |  |
| 22 | 13.577 | 2.14 | 1.53071 / 55.6 | element 11, asphere |
| 23 | -31.289 | d23 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.5 | air |  |
| 26 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -4.04877E-05 | 1.17594E-06 | -4.20151E-08 | -4E-11 |
| 6 | 0 | 1.15115E-04 | 1.18439E-06 | -4.55462E-08 | 1.18997E-10 |
| 8 | 0 | 1.58891E-04 | -1.91633E-06 | 6.27648E-07 | -3.41665E-08 |
| 9 | 0 | -1.90101E-04 | 2.59346E-06 | 1.21485E-06 | -8.98299E-08 |
| 14 | 0 | -5.27234E-04 | -4.08459E-06 | 9.62597E-08 | -4.65881E-09 |
| 15 | 0 | 3.80829E-04 | -3.07648E-06 | 1.09869E-07 | 0 |
| 22 | 0 | 2.20237E-05 | 1.52942E-06 | -9.3528E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | lens table of Example 12 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Example 12 in text.md |
| f_2 | focal length | position 2 | 10.96 | mm | 0.0438 | printed | lens table of Example 12 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.22 | mm | 0.0209 | printed | lens table of Example 12 in text.md |
| f_3 | focal length | position 3 | 24.51 | mm | 0.098 | printed | lens table of Example 12 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.11 | mm | 0.0204 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 5.08225). The
  patent means something else, or the number was misread.
