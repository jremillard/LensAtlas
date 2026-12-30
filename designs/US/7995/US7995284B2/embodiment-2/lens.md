# Zoom lens, 11 elements, 4.61 to 17.17 mm, f/3.5 to 4.8

- lens: US7995284B2/embodiment-2
- source: US7995284B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.61 to 17.17
- f_number: 3.5 to 4.8
- half_field_deg: 42.0 to 12.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 9 aspheric surfaces. The focal length is 4.61 to 17.17 mm at f/3.5 to 4.8, with a half
field of 42.0 to 12.8 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.61 | 3.5 | 42.0 | 0.41 | 6.16 | 6.89 | 2.66 |
| 2 | 8.89 | 3.9 | 23.7 | 3.94 | 2.63 | 3.98 | 5.58 |
| 3 | 17.17 | 4.8 | 12.8 | 6.16 | 0.41 | 0.57 | 8.99 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 0.8 | 1.9229 / 20.8 | element 1, asphere |
| 2 | 7.919 | 2.25 | air | asphere |
| 3 | infinity | 7.4 | 1.9037 / 31.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.678 | 2.1 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -22.36 | d6 | air | asphere |
| 7 | -20.714 | 0.42 | 1.8513 / 40.1 | element 3 |
| 8 | 5.755 | 0.81 | air | asphere |
| 9 | -22.097 | 0.4 | 1.883 / 40.8 | element 4 |
| 10 | 7.592 | 0.85 | 1.9229 / 20.8 | element 5 |
| 11 | 396.289 | d11 | air |  |
| 12 | 10.89 | 1.3 | 1.7308 / 40.5 | element 6, asphere |
| 13 | -52.416 | 0.2 | air | asphere |
| 14 | infinity | 1.5 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 13.813 | 2.3 | 1.6226 / 58.1 | element 7, asphere |
| 17 | -5.821 | 0.4 | 1.7618 / 26.6 | element 8 |
| 18 | -11.024 | d18 | air |  |
| 19 | -15.516 | 0.42 | 1.9229 / 20.9 | element 9 |
| 20 | 25.236 | 1.6 | air |  |
| 21 | 9.563 | 2.1 | 1.4849 / 70.4 | element 10 |
| 22 | -36.519 | 3.7 | air |  |
| 23 | 65.651 | 1 | 1.525 / 56.5 | element 11, asphere |
| 24 | -100 | 2.1 | air |  |
| 25 | infinity | 0.5 | 1.5567 / 58.5 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.9224E-04 | 1.2104E-05 | -9.2815E-08 | 0 |
| 2 | 0 | -7.5461E-04 | 1.2637E-05 | -3.5691E-08 | 0 |
| 5 | 0 | -3.6414E-04 | 1.6725E-06 | -1.7968E-07 | 4.375E-09 |
| 6 | 0 | -8.2666E-05 | 4.3306E-06 | -2.2578E-07 | 5.6079E-09 |
| 8 | 0 | -7.4933E-04 | -1.1011E-05 | 1.8283E-07 | 0 |
| 12 | 0 | -1.0742E-04 | 2.919E-05 | -7.915E-07 | 4.8909E-08 |
| 13 | 0 | 1.0446E-04 | 2.6386E-05 | 0 | 0 |
| 16 | 0 | -2.5912E-04 | 5.4794E-06 | -4.6459E-07 | 1.7762E-08 |
| 23 | 0 | -9.9858E-04 | 2.4656E-05 | -1.8181E-06 | 4.136E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.61 | mm | 0.0184 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.89 | mm | 0.0356 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.17 | mm | 0.0687 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
