# Zoom lens, 4 elements, 5.5 to 26.6 mm, f/2.84 to 6.02

- lens: US7212242B2/example-8
- source: US7212242B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 26.6
- f_number: 2.84 to 6.02
- half_field_deg: 31.1 to 7.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic image pickup system". It has 4
elements and 8 aspheric surfaces. The focal length is 5.5 to 26.6 mm at f/2.84 to 6.02, with a half
field of 31.1 to 7.1 degrees. The table gives 3 positions.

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
| 1 | 5.5 | 2.84 | 31.1 | 29.63 | 9.74 |
| 2 | 11.87 | 3.79 | 15.3 | 10.4 | 15 |
| 3 | 26.6 | 6.02 | 7.1 | 1.2 | 27.15 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.278 | 1.2 | 1.883 / 40.76 | element 1, asphere |
| 2 | 7.222 | 2.07 | air | asphere |
| 3 | 8.952 | 2.08 | 1.84666 / 23.78 | element 2, asphere |
| 4 | 22.635 | d4 | air | asphere |
| 5 | infinity | 0.8 | air | stop |
| 6 | 4.814 | 3.81 | 1.497 / 81.54 | element 3, asphere |
| 7 | -24.368 | 0 | air | asphere |
| 8 | 12.21 | 0.8 | 1.84666 / 23.78 | element 4, asphere |
| 9 | 6.177 | d9 | air | asphere |
| 10 | infinity | 1.44 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.8 | air |  |
| 12 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 13 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 6.00951E-04 | -8.43631E-06 | 3.37449E-08 |
| 2 | 0 | -3.7201E-04 | 2.79016E-05 | -6.20166E-07 |
| 3 | 0 | -1.09669E-03 | 1.28385E-05 | -4.91592E-08 |
| 4 | 0 | -6.10641E-04 | 3.03012E-06 | 3.35101E-08 |
| 6 | 0 | -3.63773E-04 | -1.22811E-05 | -8.74615E-07 |
| 7 | 0 | 1.68273E-03 | -1.42484E-04 | 6.05817E-06 |
| 8 | 0 | 1.58428E-03 | -8.00129E-06 | -1.87986E-06 |
| 9 | 0 | 2.15661E-03 | 1.52232E-04 | 2.4822E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 11.87 | mm | 0.0475 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 26.6 | mm | 0.106 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
