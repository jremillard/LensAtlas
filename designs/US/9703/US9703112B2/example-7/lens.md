# Zoom lens, 10 elements, 15.5 to 52.92 mm, f/3.6 to 6.29

- lens: US9703112B2/example-7
- source: US9703112B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 52.92
- f_number: 3.6 to 6.29
- half_field_deg: 41.39 to 14.47
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image-pickup apparatus". It has
10 elements and one aspheric surface. The focal length is 15.5 to 52.92 mm at f/3.6 to 6.29, with a
half field of 41.39 to 14.47 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d8 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 3.6 | 41.39 | 45.37 | 0.5 | 0.5 | 18.14 | 11.66 |
| 2 | 27.98 | 4.28 | 26.02 | 14.17 | 0.99 | 1.79 | 6.96 | 27.52 |
| 3 | 52.92 | 6.29 | 14.47 | 0.66 | 2.09 | 1.65 | 3.65 | 49.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.988 | 2 | 1.83481 / 42.7 | element 1 |
| 2 | 17.193 | 9.24 | air |  |
| 3 | -131.121 | 1.1 | 1.834 / 37.2 | element 2 |
| 4 | 32.736 | 2.45 | air |  |
| 5 | 30.207 | 3.81 | 1.84666 / 23.8 | element 3 |
| 6 | 157.442 | d6 | air |  |
| 7 | 24.325 | 4 | 1.72916 / 54.7 | element 4 |
| 8 | -116.396 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 27.299 | 1.3 | 1.6516 / 58.5 | element 5 |
| 11 | 48.916 | 0.12 | air |  |
| 12 | 17.981 | 2.42 | 1.60311 / 60.6 | element 6 |
| 13 | -30.799 | 0.8 | 1.84666 / 23.8 | element 7 |
| 14 | 48.512 | d14 | air |  |
| 15 | 43.669 | 0.7 | 1.834 / 37.2 | element 8 |
| 16 | 9.035 | 1.54 | 1.84666 / 23.8 | element 9 |
| 17 | 13.879 | d17 | air |  |
| 18 | 382.548 | 3.37 | 1.48749 / 70.2 | element 10, asphere |
| 19 | -61.409 | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 18 | 0 | -5.6762E-05 | -5.1722E-07 | 6.2887E-09 | -1.0299E-10 | 4.7961E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | lens table of Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.66 | mm | 0.0466 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 27.98 | mm | 0.112 | printed | lens table of Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.52 | mm | 0.11 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 52.92 | mm | 0.212 | printed | lens table of Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 49.8 | mm | 0.199 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
