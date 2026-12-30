# Zoom lens, 10 elements, 6.62 to 45.35 mm, f/3.39 to 5.03

- lens: US7605987B2/example-5
- source: US7605987B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 45.35
- f_number: 3.39 to 5.03
- half_field_deg: 33.205 to 4.915
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and imaging apparatus
incorporating the same". It has 10 elements and 5 aspheric surfaces. The focal length is 6.62 to
45.35 mm at f/3.39 to 5.03. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.39 | 33.205 | 0.52 | 14.87 | 4.34 | 5.59 |
| 2 | 17.11 | 4.33 | 12.865 | 5.99 | 7.66 | 9.81 | 6.28 |
| 3 | 45.35 | 5.03 | 4.915 | 10.73 | 0.77 | 14.71 | 3.41 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25 | 0.8 | 1.94595 / 17.98 | element 1 |
| 2 | 17.159 | 0.15 | air |  |
| 3 | 14.915 | 3.51 | 1.6935 / 53.2 | element 2 |
| 4 | -47.815 | d4 | air | asphere |
| 5 | -16.138 | 0.05 | 1.52288 / 52.5 | element 3, asphere |
| 6 | -40.492 | 0.75 | 1.83481 / 42.71 | element 4 |
| 7 | 25.804 | 1.49 | air |  |
| 8 | -12.406 | 0.65 | 1.883 / 40.76 | element 5 |
| 9 | 11.312 | 0.48 | air |  |
| 10 | 16.986 | 1.85 | 1.94595 / 17.98 | element 6 |
| 11 | -50.96 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 4.402 | 2.54 | 1.51633 / 64.14 | element 7, asphere |
| 14 | -18.772 | 0.15 | air | asphere |
| 15 | 5.696 | 1.01 | 1.48749 / 70.44 | element 8 |
| 16 | 6.606 | 0.45 | 2.00069 / 25.46 | element 9 |
| 17 | 3.368 | d17 | air |  |
| 18 | 21.508 | 2.5 | 1.58313 / 59.46 | element 10, asphere |
| 19 | -21.022 | d19 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 3.59203E-05 | -4.72285E-08 | -3.21644E-11 | 1.24013E-12 | -4.09182E-10 |
| 5 | 0 | 6.57952E-04 | -8.50187E-06 | 1.78708E-07 | -1.22119E-09 | -4.09182E-10 |
| 13 | 0 | -1.06776E-03 | -1.41521E-05 | -2.73899E-06 | 2.07446E-07 | -4.09182E-10 |
| 14 | 0 | 6.77095E-04 | 2.56673E-05 | -4.33897E-06 | 5.88569E-07 | -4.09182E-10 |
| 18 | 0 | 1.5446E-04 | 9.65081E-06 | -6.32991E-07 | 2.45318E-08 | -4.09182E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 17.11 | mm | 0.0684 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 45.35 | mm | 0.181 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
