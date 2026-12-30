# Zoom lens, 5 elements, 5.07 to 14.3 mm, f/3.05 to 5.06

- lens: US7599127B2/example-3
- source: US7599127B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 14.3
- f_number: 3.05 to 5.06
- half_field_deg: 32.45 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 5 elements and 2
aspheric surfaces. The focal length is 5.07 to 14.3 mm at f/3.05 to 5.06, with a half field of 32.45
to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.05 | 32.45 | 15.3719 | 7.44162 | 1.000422 |
| 2 | 8.5 | 3.8 | 19.85 | 7.60094 | 10.86533 | 1.000692 |
| 3 | 14.3 | 5.06 | 11.9 | 2.93235 | 16.68123 | 1.001325 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.1156 | 1.3 | 1.8061 / 40.88 | element 1 |
| 2 | 4.3116 | 2 | air | asphere |
| 3 | 8.0822 | 1.4 | 1.808095 / 22.76 | element 2 |
| 4 | 18.7618 | d4 | air |  |
| 5 | 5.2613 | 2.6 | 1.58913 / 61.18 | element 3, asphere |
| 6 | -180.3166 | 0.4 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 12.6651 | 0.8 | 1.84666 / 23.78 | element 4 |
| 9 | 4.5143 | 0.3 | air |  |
| 10 | 8.0269 | 1.9 | 1.54072 / 47.22 | element 5 |
| 11 | -16.4446 | d11 | air |  |
| 12 | infinity | 1.703 | 1.54437 / 70.51 |  |
| 13 | infinity | 0.5 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.7574 | 1.8211E-03 | -3.2523E-05 | 1.4501E-06 | -3.2594E-08 |
| 5 | -1.6195 | 7.5299E-04 | -3.8856E-06 | -1.6801E-08 | 1E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 8.5 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 14.3 | mm | 0.0572 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.051 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
