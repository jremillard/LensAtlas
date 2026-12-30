# Zoom lens, 17 elements, 16 to 42 mm, f/2.6

- lens: US9329372B2/embodiment-6
- source: US9329372B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16 to 42
- f_number: 2.6
- half_field_deg: 44.18 to 20.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 17 elements and 3 aspheric surfaces. The focal length is 16 to 42 mm at f/2.6,
with a half field of 44.18 to 20.32 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d17 | d22 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 16 | 2.6 | 44.18 | 29.37 | 2.73 | 30 | 39.99 |
| 2 | 28 | 2.6 | 29.05 | 9.57 | 31.58 | 19.92 | 41.02 |
| 3 | 42 | 2.6 | 20.32 | 1.99 | 54.18 | 1.94 | 43.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.00463 | 3.5 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 28.48353 | 22.08135 | air |  |
| 3 | -205.17955 | 2.5 | 1.651597 / 58.55 | element 2 |
| 4 | 46.49354 | 2.75498 | air |  |
| 5 | 44.98637 | 4.94085 | 1.654115 / 39.7 | element 3 |
| 6 | 77.25988 | 13.54376 | air |  |
| 7 | 176.88727 | 4.75286 | 1.717362 / 29.5 | element 4 |
| 8 | -183.64728 | 3.80595 | air |  |
| 9 | -78.4572 | 2.5 | 1.58913 / 61.14 | element 5 |
| 10 | 282.67057 | d10 | air |  |
| 11 | 122.74585 | 6.17776 | 1.59522 / 67.74 | element 6 |
| 12 | -164.35557 | 0.2 | air |  |
| 13 | -916.62183 | 2 | 1.805181 / 25.42 | element 7 |
| 14 | 75.71908 | 7.69391 | 1.496999 / 81.54 | element 8 |
| 15 | -107.18472 | 0.2 | air |  |
| 16 | 72.03817 | 8.00176 | 1.583126 / 59.38 | element 9, asphere |
| 17 | -101.14319 | d17 | air | asphere |
| 18 | -58.31172 | 1 | 1.58913 / 61.14 | element 10 |
| 19 | 86.61403 | 2 | air |  |
| 20 | -124.67051 | 1 | 1.834 / 37.16 | element 11 |
| 21 | 45.32366 | 4.3721 | 1.85478 / 24.8 | element 12 |
| 22 | -175.42974 | d22 | air |  |
| 23 | infinity | 0.98743 | air | stop |
| 24 | 46.68453 | 4.11669 | 1.696797 / 55.53 | element 13 |
| 25 | -605.86282 | 11.14904 | air |  |
| 26 | 108.99092 | 1.2 | 1.654115 / 39.7 | element 14 |
| 27 | 23.80112 | 5.38307 | 1.496999 / 81.54 | element 15 |
| 28 | -98.53064 | 6.75821 | air |  |
| 29 | 73.61813 | 5.17741 | 1.43875 / 94.93 | element 16 |
| 30 | -27.50019 | 1.2 | 1.720467 / 34.7 | element 17 |
| 31 | -129.61057 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.93169E-06 | -2.07535E-10 | 5.80702E-13 | -3.53624E-16 | 1.73149E-19 |
| 16 | 0 | -1.58493E-06 | 4.93078E-09 | -1.62831E-11 | 2.94648E-14 | -2.40387E-17 |
| 17 | 0 | -8.21603E-07 | 5.37705E-09 | -1.82082E-11 | 3.38552E-14 | -2.74747E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16 | mm | 0.064 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.99 | mm | 0.16 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 28 | mm | 0.112 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.02 | mm | 0.164 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 42 | mm | 0.168 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 43.98 | mm | 0.176 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
