# Zoom lens, 6 elements, 6.67 to 18.95 mm, f/4.12 to 7.05

- lens: US5999329A/table-7
- source: US5999329A
- example: Eighth Embodiment (Table 7) in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.67 to 18.95
- f_number: 4.12 to 7.05
- half_field_deg: 25.07 to 9.36
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 6
elements with spherical surfaces only. The focal length is 6.67 to 18.95 mm at f/4.12 to 7.05, with
a half field of 25.07 to 9.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 6.67 | 4.12 | 25.07 | 9.56 | 1 | 3.49 | 0.4847 |
| 2 | 13 | 5.7 | 13.38 | 3.5244 | 1.5257 | 7.0904 | 2.4085 |
| 3 | 18.95 | 7.05 | 9.36 | 1.35 | 2.3298 | 8.6233 | 2.234 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.5428 | 0.8 | 1.77621 / 49.61 | element 1 |
| 2 | 6.3192 | d2 | air |  |
| 3 | 9.3877 | 1.1 | 1.83962 / 42.97 | element 2 |
| 4 | -18.8141 | 0.1 | air |  |
| 5 | 3.8661 | 1.3 | 1.48914 / 70.45 | element 3 |
| 6 | 23.8602 | 0.3 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -11.6608 | 0.8 | 1.85504 / 23.83 | element 4 |
| 9 | 3.0676 | 1.5 | air |  |
| 10 | 69.9035 | 1.3 | 1.52033 / 58.96 | element 5 |
| 11 | -5.927 | d11 | air |  |
| 12 | -75.2361 | 2.2 | 1.77621 / 49.61 | element 6 |
| 13 | -8.4665 | d13 | air |  |
| 14 | infinity | 3.05 | 1.51872 / 64.2 |  |
| 15 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.67 | mm | 0.0267 | printed | Eighth Embodiment (Table 7) in text.md |
| f_2 | focal length | position 2 | 13 | mm | 0.052 | printed | Eighth Embodiment (Table 7) in text.md |
| f_3 | focal length | position 3 | 18.95 | mm | 0.0758 | printed | Eighth Embodiment (Table 7) in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Index: The text says that the refractive index is at the e line.
