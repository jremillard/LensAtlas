# Zoom lens, 12 elements, 5.43 to 21.15 mm, f/3.51 to 6.03

- lens: US8599491B2/example-6
- source: US8599491B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.43 to 21.15
- f_number: 3.51 to 6.03
- half_field_deg: 78.58 to 20.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and electronic imaging apparatus
incorporating the same". It has 12 elements and 4 aspheric surfaces. The focal length is 5.43 to
21.15 mm at f/3.51 to 6.03, with a half field of 78.58 to 20.18 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d14 | d16 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.43 | 3.51 | 78.58 | 0.3 | 3.53 | 2 | 5.33 | 4.74 | 1.5 |
| 2 | 13.8 | 5.25 | 31.02 | 3.32 | 1.21 | 0.89 | 1.63 | 8.36 | 2 |
| 3 | 21.15 | 6.03 | 20.18 | 5.18 | 0.6 | 0.4 | 0.3 | 7.92 | 3 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 220.658 | 0.5 | 1.63493 / 23.9 | element 1 |
| 2 | 12.198 | 1.9 | air | asphere |
| 3 | infinity | 7.8 | 1.816 / 46.62 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 37.263 | 1.24 | 1.497 / 81.61 | element 2 |
| 6 | -17.82 | 0.1 | air |  |
| 7 | 9.132 | 1.36 | 1.52542 / 55.78 | element 3 |
| 8 | -151.105 | d8 | air |  |
| 9 | -133.261 | 0.3 | 1.883 / 40.76 | element 4 |
| 10 | 6.357 | 0.85 | air |  |
| 11 | -14.627 | 0.5 | 1.7725 / 49.6 | element 5 |
| 12 | 5.667 | 0.97 | 1.92286 / 18.9 | element 6 |
| 13 | 19.219 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 7.141 | 0.99 | 1.52542 / 55.78 | element 7, asphere |
| 16 | 84.808 | d16 | air |  |
| 17 | 6.271 | 1.86 | 1.497 / 81.61 | element 8 |
| 18 | -16.417 | 0.3 | air |  |
| 19 | 6.041 | 1.37 | 1.52542 / 55.78 | element 9, asphere |
| 20 | infinity | 0.5 | 1.63493 / 23.9 | element 10 |
| 21 | 4.51 | d21 | air | asphere |
| 22 | -10 | 0.5 | 1.52542 / 55.78 | element 11 |
| 23 | 483.582 | d23 | air |  |
| 24 | 30 | 1.44 | 1.52542 / 55.78 | element 12 |
| 25 | -15 | 0.36 | air |  |
| 26 | infinity | 1.55 | 1.51633 / 64.14 |  |
| 27 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 8.26967E-05 | 0 | 0 |
| 15 | 0 | -5.95864E-04 | -1.6112E-06 | 0 |
| 19 | 0 | -2.87785E-04 | -4.24082E-05 | -6.46386E-06 |
| 21 | 0 | 1.75984E-03 | 5.35614E-05 | -1.3556E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.43 | mm | 0.0217 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.73 | mm | 0.012 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 13.8 | mm | 0.0552 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.71 | mm | 0.011 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 21.15 | mm | 0.0846 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.72 | mm | 0.0106 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
