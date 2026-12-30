# Zoom lens, 6 elements, 7.512 to 21.635 mm, f/2.88 to 4.76

- lens: US7471459B2/example-10
- source: US7471459B2
- example: Example 10, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.512 to 21.635
- f_number: 2.88 to 4.76
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 7.512 to 21.635 mm
at f/2.88 to 4.76. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 7.512 | 2.88 | not given | 16.35 | 4.2 | 5.83 |
| 2 | 14.376 | 3.78 | not given | 5.11 | 4.23 | 10.66 |
| 3 | 21.635 | 4.76 | not given | 1.03 | 4.65 | 15.58 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.434 | 0.9 | 1.8061 / 40.92 | element 1 |
| 2 | 6.474 | 1.53 | air | asphere |
| 3 | 9.933 | 2.02 | 2.00069 / 25.46 | element 2 |
| 4 | 21.902 | d4 | air |  |
| 5 | infinity | -0.63 | air | stop |
| 6 | 5.753 | 2.06 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 35.23 | 1.27 | 1.84666 / 23.78 | element 4 |
| 8 | 5.202 | 2.06 | 1.58313 / 59.38 | element 5 |
| 9 | 16.552 | d9 | air | asphere |
| 10 | 14 | 1.24 | 1.52542 / 55.78 | element 6, asphere |
| 11 | 41.056 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.43 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -3.501 | 1.3959E-03 | -2.94154E-05 | 6.7301E-07 | -7.13429E-09 |
| 6 | -2.429 | 1.61259E-03 | -1.94631E-05 | 2.01443E-06 | -5.44542E-08 |
| 9 | -4.333 | 2.2779E-03 | 1.03782E-05 | 2.09837E-05 | -4.69417E-07 |
| 10 | 0 | -1.47199E-04 | 5.67379E-06 | 4.82046E-07 | -1.84788E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.512 | mm | 0.03 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 14.376 | mm | 0.0575 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 21.635 | mm | 0.0865 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
