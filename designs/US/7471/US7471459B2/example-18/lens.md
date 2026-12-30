# Zoom lens, 6 elements, 6.57 to 18.98 mm, f/3.45 to 5.78

- lens: US7471459B2/example-18
- source: US7471459B2
- example: Example 18, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 18.98
- f_number: 3.45 to 5.78
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.57 to 18.98 mm at
f/3.45 to 5.78. The table gives 3 positions.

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
| 1 | 6.57 | 3.45 | not given | 12 | 3.43 | 6.14 |
| 2 | 12.42 | 4.54 | not given | 3.86 | 3.42 | 10.68 |
| 3 | 18.98 | 5.78 | not given | 0.75 | 3.98 | 15.63 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.92 | 0.5 | 1.80495 / 40.9 | element 1 |
| 2 | 4.37 | 1.57 | air | asphere |
| 3 | 6.67 | 1.62 | 2.00069 / 25.46 | element 2 |
| 4 | 10.33 | d4 | air |  |
| 5 | infinity | -0.35 | air | stop |
| 6 | 4.62 | 2.21 | 1.8061 / 40.73 | element 3, asphere |
| 7 | 50 | 0.54 | 1.84666 / 23.78 | element 4 |
| 8 | 4.6 | 1.69 | 1.51553 / 64 | element 5 |
| 9 | 11.68 | d9 | air | asphere |
| 10 | 11.34 | 1 | 1.53113 / 55.8 | element 6, asphere |
| 11 | 74.73 | d11 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.149 | 1.24435E-03 | -1.98574E-05 | 3.59908E-06 | -1.88547E-07 | 4.156E-09 |
| 6 | -0.865 | 1.08744E-03 | 4.80167E-06 | 4.78886E-06 | -2.7171E-07 | 0 |
| 9 | -0.991 | 4.35654E-03 | 1.14301E-04 | 1.01025E-04 | -5.58436E-06 | 0 |
| 10 | 0 | -2.55757E-04 | 1.69488E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | lens table of Example 18 in text.md |
| f_2 | focal length | position 2 | 12.42 | mm | 0.0497 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 18.98 | mm | 0.0759 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
