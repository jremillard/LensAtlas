# Zoom lens, 12 elements, 5.79 to 57.84 mm, f/3.5 to 5.6

- lens: US7417801B2/example-3
- source: US7417801B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.79 to 57.84
- f_number: 3.5 to 5.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image pickup optical system and image
pickup apparatus". It has 12 elements and 5 aspheric surfaces. The focal length is 5.79 to 57.84 mm
at f/3.5 to 5.6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.79 | 3.5 | not given | 0.7 | 15.41 | 4.51 | 3.71 |
| 2 | 18.49 | 4.97 | not given | 7.44 | 3.37 | 10.11 | 10.15 |
| 3 | 57.84 | 5.6 | not given | 19.61 | 0.7 | 21.73 | 1.2 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.15 | 0.8 | 1.84666 / 23.78 | element 1 |
| 2 | 14.897 | 1 | air |  |
| 3 | 16.028 | 3 | 1.75857 / 50.27 | element 2 |
| 4 | -256.02 | d4 | air |  |
| 5 | 48.374 | 0.8 | 1.883 / 40.8 | element 3 |
| 6 | 5.422 | 2.51 | air |  |
| 7 | -19.832 | 0.8 | 1.60568 / 61.62 | element 4 |
| 8 | 17.117 | 0.1 | air |  |
| 9 | 10.173 | 1.56 | 1.92286 / 20.9 | element 5 |
| 10 | 35.484 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 10.253 | 1.42 | 1.8061 / 40.73 | element 6 |
| 13 | 37.017 | 1 | air |  |
| 14 | 9.091 | 1.77 | 1.69143 / 48.76 | element 7 |
| 15 | -12.5 | 0.7 | 1.90477 / 26.66 | element 8 |
| 16 | 14.304 | 0.96 | air |  |
| 17 | 14.345 | 1.2 | 1.53048 / 55.72 | element 9, asphere |
| 18 | 32.037 | d18 | air | asphere |
| 19 | 29.257 | 1.2 | 1.6028 / 28.3 | element 10, asphere |
| 20 | 12.402 | 0.48 | air | asphere |
| 21 | 14.217 | 2.4 | 1.53048 / 55.72 | element 11 |
| 22 | -22.239 | d22 | air | asphere |
| 23 | -9.058 | 0.8 | 1.91448 / 23.2 | element 12 |
| 24 | -10.24 | 0.8 | air |  |
| 25 | infinity | 1.36 | 1.5168 / 64.2 |  |
| 26 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 17 | 0 | 2.23084E-03 | 9.03224E-05 | -2.4053E-06 |
| 18 | 0 | 3.12782E-03 | 1.41539E-04 | -7.20879E-07 |
| 19 | 0 | -7.52833E-04 | 3.09722E-05 | -8.48929E-07 |
| 20 | 0 | -6.19692E-04 | 1.68655E-05 | -5.22609E-07 |
| 22 | 0 | -2.01934E-04 | 8.049E-07 | -1.6688E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.79 | mm | 0.0232 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 18.49 | mm | 0.074 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 57.84 | mm | 0.231 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
