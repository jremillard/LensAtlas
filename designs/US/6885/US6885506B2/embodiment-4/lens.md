# Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.5-5.8, embodiment 4

- lens: US6885506B2/embodiment-4
- source: US6885506B2
- example: Embodiment 4, table 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 18.6 to 53.34
- f_number: 3.5 to 5.8
- half_field_deg: 50.8 to 21.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 16 elements
and 2 aspheric surfaces. The focal length is 18.6 to 53.34 mm at f/3.5 to 5.8, with a half field of
50.8 to 21.5 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d12 | d17 | d20 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.5 | 50.8 | 18.61 | 27.54 | 2.44 | 15.4 | 39.38 |
| 2 | 24 | 3.8 | 42.3 | 15.12 | 13.6 | 2.45 | 15.38 | 48.08 |
| 3 | 35 | 4.5 | 31.1 | 8.93 | 3.92 | 6.47 | 11.37 | 59.74 |
| 4 | 53.34 | 5.8 | 21.5 | 1.52 | 3.1 | 15.53 | 2.3 | 74.51 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.009 | 1.6 | 1.804 / 46.6 | element 1 |
| 2 | 21.734 | 0.3 | 1.527 / 43.7 | element 2 |
| 3 | 17.586 | 6.4 | air | asphere |
| 4 | 41.805 | 1.6 | 1.7725 / 49.6 | element 3 |
| 5 | 25.044 | 7.89 | air |  |
| 6 | -82.736 | 1.5 | 1.6968 / 55.5 | element 4 |
| 7 | 82.736 | 0.12 | air |  |
| 8 | 41.175 | 4.16 | 1.84666 / 23.8 | element 5 |
| 9 | 196.553 | d9 | air |  |
| 10 | 67.632 | 4.64 | 1.56732 / 42.8 | element 6 |
| 11 | -24.451 | 1.6 | 1.8061 / 40.9 | element 7 |
| 12 | -97.694 | d12 | air | stop |
| 13 | 61.623 | 4.31 | 1.51633 / 64.1 | element 8 |
| 14 | -31.194 | 0.2 | air |  |
| 15 | 35.96 | 5.18 | 1.51633 / 64.1 | element 9 |
| 16 | -23.33 | 1.3 | 1.8061 / 33.3 | element 10 |
| 17 | -539.305 | d17 | air |  |
| 18 | -66.396 | 2.4 | 1.80518 / 25.4 | element 11 |
| 19 | -28.215 | 1.3 | 1.7725 / 49.6 | element 12 |
| 20 | 92.939 | d20 | air |  |
| 21 | -153.678 | 0.3 | 1.527 / 43.7 | element 13, asphere |
| 22 | -118.608 | 5.68 | 1.6516 / 58.5 | element 14 |
| 23 | -21.85 | 1.61 | air |  |
| 24 | -98.915 | 1.5 | 1.834 / 37.2 | element 15 |
| 25 | 28.49 | 6.35 | 1.56384 / 60.7 | element 16 |
| 26 | -88.596 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.5448E-06 | 8.7109E-09 | -2.5017E-11 |
| 21 | -1 | -2.5469E-05 | 3.1819E-09 | -1.0737E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | Embodiment 4, table 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 39.38 | mm | 0.3 | printed | Embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 4, table 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 48.08 | mm | 0.3 | printed | Embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Embodiment 4, table 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 59.74 | mm | 0.3 | printed | Embodiment 4, table 4 in text.md |
| f_4 | focal length | position 4 | 53.34 | mm | 0.213 | printed | Embodiment 4, table 4 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 74.51 | mm | 0.3 | printed | Embodiment 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 21 is printed as 153.678 and was read as -153.678 (surface 23 of example 2
  is of the same kind): only then do all four focal lengths and back distances follow.
- The stop is 1.70 mm in front of surface 13 and moves with it.
- Away from the axis the picture is not sharp with the printed numbers. A minus sign at `A6` of
  surface 21, as in embodiment 2, makes it much better but not good at the short end, so the row
  was left as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
