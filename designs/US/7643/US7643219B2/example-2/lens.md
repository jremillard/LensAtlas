# Zoom lens, 9 elements, 5.1 to 49.1 mm, f/3.38 to 6

- lens: US7643219B2/example-2
- source: US7643219B2
- example: Example 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 5.1 to 49.1
- f_number: 3.38 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 9 elements and 8 aspheric surfaces. The focal length is 5.1 to 49.1 mm at f/3.38
to 6. The table gives 5 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.38 | not given | 0.3 | 11.25 | 3.42 | 6.14 |
| 2 | 7.89 | 3.69 | not given | 4.45 | 7.78 | 4.11 | 7.22 |
| 3 | 17.01 | 5.1 | not given | 9.47 | 4.56 | 13.82 | 7 |
| 4 | 26.01 | 5.51 | not given | 13.73 | 3.69 | 16.4 | 5.7 |
| 5 | 49.1 | 6 | not given | 18.1 | 1.34 | 18.37 | 3.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.384 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 15.2 | 3.85 | 1.497 / 81.54 | element 2 |
| 3 | -87.716 | d3 | air | asphere |
| 4 | -23.736 | 0.8 | 1.83481 / 42.71 | element 3, asphere |
| 5 | 5.792 | 1.77 | air | asphere |
| 6 | 68.588 | 1.6 | 1.94595 / 17.98 | element 4 |
| 7 | -14.185 | 0.6 | 1.7725 / 49.6 | element 5 |
| 8 | 85.921 | d8 | air | asphere |
| 9 | infinity | 0.3 | air |  |
| 10 | 4.18 | 2.35 | 1.497 / 81.54 | element 6, asphere |
| 11 | -14.786 | 0.1 | air | asphere |
| 12 | 5.675 | 0.7 | 2.0017 / 20.64 | element 7 |
| 13 | 3.607 | d13 | air | asphere |
| 14 | 37.999 | 1.6 | 1.7432 / 49.34 | element 8 |
| 15 | -19.254 | 0 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -55.02 | 0.4 | 1.52542 / 55.78 | element 9, asphere |
| 18 | -59.976 | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.98648E-05 | -2.06809E-08 | 0 | -8.23181E-09 |
| 4 | 0 | 1.19346E-03 | -4.90496E-05 | 9.8216E-07 | -8.23181E-09 |
| 5 | 0 | 1.22557E-03 | 3.60513E-05 | -2.55133E-06 | -1.82267E-08 |
| 8 | 0 | -5.35762E-04 | -1.58676E-05 | 4.60963E-07 | -4.90426E-09 |
| 10 | 0 | -1.28368E-03 | -2.82048E-05 | -3.78597E-06 | -7.30725E-08 |
| 11 | 0 | 9.33519E-04 | -6.37821E-05 | 2.56978E-06 | -2.74414E-08 |
| 13 | 0 | -2.32547E-05 | 8.05407E-05 | 0 | 0 |
| 17 | 0.009 | -4.23673E-07 | 4.42225E-09 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 7.89 | mm | 0.0316 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 17.01 | mm | 0.068 | printed | lens table of Example 2 in text.md |
| f_4 | focal length | position 4 | 26.01 | mm | 0.104 | printed | lens table of Example 2 in text.md |
| f_5 | focal length | position 5 | 49.1 | mm | 0.196 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
