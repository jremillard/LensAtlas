# Zoom lens, 5 elements, 5.5 to 16 mm, f/2.92 to 4.78

- lens: US7667900B2/table-1
- source: US7667900B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.5 to 16
- f_number: 2.92 to 4.78
- half_field_deg: 35.95 to 13.19
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system and optical apparatus using the
same". It has 5 elements and 3 aspheric surfaces. The focal length is 5.5 to 16 mm at f/2.92 to
4.78, with a half field of 35.95 to 13.19 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.05875 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.5 | 2.92 | 35.945 | 15.33691 | 6.92749 | 1.433253 |
| 2 | 9.5 | 3.67 | 21.79 | 5.9722 | 9.66744 | 1.433459 |
| 3 | 16 | 4.78 | 13.19 | 0.74113 | 14.11985 | 1.433911 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.5603 | 1 | 1.8361 / 40.43 | element 1 |
| 2 | 4.7895 | 1.5652 | air | asphere |
| 3 | 7.6599 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 17.6635 | d4 | air |  |
| 5 | 4.3651 | 1.8 | 1.755 / 52.32 | element 3 |
| 6 | 90 | 0.1175 | air |  |
| 7 | -30.7854 | 1 | 1.82114 / 24.06 | element 4, asphere |
| 8 | 8.0018 | 0.5302 | air |  |
| 9 | 20.7522 | 1.1 | 1.62263 / 58.19 | element 5 |
| 10 | -21.2884 | d10 | air | asphere |
| 11 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.4 | air |  |
| 13 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.7005 | 2.7988E-04 | 4.5251E-07 | 1.2038E-07 | -2.6493E-09 |
| 7 | 69 | 3.3103E-04 | 6.8125E-05 | 9.4193E-07 | -2.762E-08 |
| 10 | -93.7552 | 2.0634E-03 | 4.2137E-04 | -1.5158E-05 | 6.9094E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.4329 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 9.5 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.4329 | mm | 0.006 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.4329 | mm | 0.008 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the lens table does not have it. The text says that it is next to the image side of the
  third lens, without a distance, so the middle of the air space is taken.
