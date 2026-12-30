# Zoom lens, 5 elements, 5.952 to 17.097 mm, f/3.26 to 5.7

- lens: US7436601B2/embodiment-2
- source: US7436601B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.952 to 17.097
- f_number: 3.26 to 5.7
- half_field_deg: 32.25 to 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-group zoom lens and an electronic imaging
apparatus having it". It has 5 elements and 3 aspheric surfaces. The focal length is 5.952 to 17.097
mm at f/3.26 to 5.7, with a half field of 32.25 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 |
|---|---|---|---|---|---|
| 1 | 5.952 | 3.26 | 32.25 | 10.8 | 8.64 |
| 2 | 10.088 | 4.16 | 19.85 | 4.8 | 12.53 |
| 3 | 17.097 | 5.7 | 11.9 | 1.26 | 19.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.387 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 3.854 | 1.77 | air | asphere |
| 3 | 7.382 | 1.62 | 1.84666 / 23.78 | element 2 |
| 4 | 17.384 | d4 | air |  |
| 5 | infinity | -0.26 | air | stop |
| 6 | 4.855 | 2.52 | 1.58313 / 59.38 | element 3, asphere |
| 7 | 37.142 | 2.32 | 1.84666 / 23.78 | element 4 |
| 8 | 6.503 | 1.93 | 1.51633 / 64.14 | element 5 |
| 9 | -15.584 | d9 | air | asphere |
| 10 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 11 | infinity | 0.6 | air |  |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.766 | 3.15109E-04 | -1.4525E-07 | 6.20761E-09 | -1.86943E-09 |
| 6 | -3.522 | 3.33417E-03 | -1.26709E-04 | 9.03084E-06 | -3.57915E-07 |
| 9 | -36.821 | 8.5637E-04 | 2.19507E-04 | -7.65093E-06 | 2.14774E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.952 | mm | 0.0238 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10.088 | mm | 0.0404 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 17.097 | mm | 0.0684 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
