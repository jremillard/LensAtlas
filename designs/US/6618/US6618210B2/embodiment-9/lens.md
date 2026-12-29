# Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.74 to 3.83

- lens: US6618210B2/embodiment-9
- source: US6618210B2
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 13.28
- f_number: 2.74 to 3.83
- half_field_deg: 29.65 to 10.65
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system and image pickup
apparatus having the same". It has 8 elements and 3 aspheric surfaces. The focal length is 4.39 to
13.28 mm at f/2.74 to 3.83, with a half field of 29.65 to 10.65 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.39 | 2.74 | 29.65 | 18.29793 | 3.72779 | 6.49849 |
| 2 | 7.36 | 3.08 | 18.75 | 7.99696 | 2.79199 | 10.56281 |
| 3 | 13.28 | 3.83 | 10.65 | 1.4 | 3.65481 | 18.38607 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.088 | 2.3 | 1.84666 / 23.78 | element 1 |
| 2 | -35.1849 | 0.2 | air |  |
| 3 | -65.7634 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 4.461 | 3.1218 | air |  |
| 5 | 13.0318 | 1.1 | 1.49241 / 57.66 | element 3, asphere |
| 6 | 19.9534 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 14.3782 | 1 | 1.49241 / 57.66 | element 4, asphere |
| 9 | 19.8421 | 0.1 | air |  |
| 10 | 5.44 | 2.5 | 1.51633 / 64.14 | element 5 |
| 11 | -52.8689 | 1 | 1.7847 / 26.29 | element 6 |
| 12 | 14.9521 | 0.8 | air |  |
| 13 | -987.0956 | 1.2 | 1.49241 / 57.66 | element 7 |
| 14 | 982.9308 | d14 | air | asphere |
| 15 | 15.7957 | 1.8 | 1.48749 / 70.23 | element 8 |
| 16 | -17.0241 | d16 | air |  |
| 17 | infinity | 1.9 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 20 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 8.6004E-04 | -1.3646E-05 | 1.6576E-06 |
| 8 | 0 | -2.893E-05 | 6.0475E-06 | -1.4072E-07 |
| 14 | 0 | 1.6825E-03 | 1.08E-05 | 3.9927E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.0294 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.0531 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
