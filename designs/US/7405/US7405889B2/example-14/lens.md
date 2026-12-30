# Zoom lens, 5 elements, 6.66 to 17.35 mm, f/3.27 to 5.28

- lens: US7405889B2/example-14
- source: US7405889B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.66 to 17.35
- f_number: 3.27 to 5.28
- half_field_deg: 29.305 to 11.735
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. and Olympus Corporation from the patent "Optical system and
imaging system incorporating it". It has 5 elements and 2 aspheric surfaces. The focal length is
6.66 to 17.35 mm at f/3.27 to 5.28, with a half field of 29.3 to 11.73 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 6.66 | 3.27 | 29.305 | 12.66 | 9.8 |
| 2 | 10.88 | 4.06 | 18.445 | 5.55 | 13.25 |
| 3 | 17.35 | 5.28 | 11.735 | 1.37 | 18.54 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.691 | 1.2 | 1.80495 / 40.93 | element 1 |
| 2 | 4.45 | 2.33 | air | asphere |
| 3 | 8.294 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 16.326 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.441 | 3.89 | 1.51603 / 64.02 | element 3 |
| 7 | -9.298 | 0.98 | 1.8081 / 22.76 | element 4 |
| 8 | -279.238 | 0.74 | 1.51603 / 64.02 | element 5 |
| 9 | -60 | d9 | air | asphere |
| 10 | infinity | 0.76 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.5 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 2 | -0.705 | -5.57868E-03 | 3.37216E-05 | 4.60028E-05 | -4.71414E-06 | 1.6155E-07 |
| 9 | -10.651 | 0 | 3.53185E-03 | 1.08265E-04 | 2.25584E-05 | -2.80053E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.66 | mm | 0.0266 | printed | lens table of Example 14 in text.md |
| f_2 | focal length | position 2 | 10.88 | mm | 0.0435 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 17.35 | mm | 0.0694 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
