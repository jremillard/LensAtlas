# Zoom lens, 9 elements, 4.8 to 19.2 mm, f/2.8 to 4.52

- lens: US5798872A/embodiment-2
- source: US5798872A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.8 to 19.2
- f_number: 2.8 to 4.52
- half_field_deg: 35.8 to 9.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 4.8 to 19.2 mm at f/2.8 to 4.52, with a half field of 35.8 to
9.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.8 | 2.8 | 35.8 | 1.21911 | 12.78374 | 9.63508 | 1 |
| 2 | 9.6 | 3.08 | 17.7 | 8.77823 | 5.22462 | 6.89535 | 3.73973 |
| 3 | 19.2 | 4.52 | 9.1 | 12.00073 | 2.00212 | 1.5 | 9.13508 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.6636 | 4.8 | 1.48749 / 70.21 | element 1 |
| 2 | -533.1705 | d2 | air |  |
| 3 | 31.7012 | 1 | 1.7725 / 49.6 | element 2 |
| 4 | 4.7345 | 4.2362 | air |  |
| 5 | 23.3134 | 1 | 1.48749 / 70.21 | element 3 |
| 6 | 18.3749 | 2.8 | 1.72825 / 28.46 | element 4 |
| 7 | 22.8073 | d7 | air | asphere |
| 8 | infinity | 1 | air | stop |
| 9 | 8.6138 | 1 | 1.6968 / 55.53 | element 5 |
| 10 | 4.4182 | 2.5 | 1.56138 / 45.19 | element 6 |
| 11 | 12.2819 | d11 | air |  |
| 12 | 7.5867 | 2.9721 | 1.713 / 53.84 | element 7, asphere |
| 13 | -232.4255 | 0.15 | air |  |
| 14 | 27.2266 | 0.9866 | 1.84666 / 23.78 | element 8 |
| 15 | 7.0388 | 1.6607 | air |  |
| 16 | 20.388 | 2.2 | 1.7725 / 49.6 | element 9 |
| 17 | -20.2739 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.15 |  |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 2.1 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.22 | 1.617 / 62.8 |  |
| 22 | infinity | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 24 | infinity | 1.9798 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | 0 | -3.398E-04 | -1.852E-05 | -1.7438E-08 |
| 12 | 0 | -2.4947E-04 | 3.4277E-08 | -7.8226E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 9.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.2 | mm | 0.0768 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
