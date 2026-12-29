# Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.85 to 2.35

- lens: US5189558A/embodiment-17
- source: US5189558A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.85 to 2.35
- half_field_deg: 25.18 to 3.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.85
to 2.35, with a half field of 25.18 to 3.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.85 | 25.18 | 0.7 | 15.571 | 5.966 | 3.459 |
| 2 | 18.38 | 2.04 | 9.72 | 9.559 | 6.713 | 3.317 | 6.108 |
| 3 | 50.44 | 2.35 | 3.57 | 15.671 | 0.6 | 7.925 | 1.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.3774 | 1.2 | 1.84666 / 23.78 | element 1 |
| 2 | 17.7731 | 4.9 | 1.56873 / 63.16 | element 2 |
| 3 | 657.199 | 0.15 | air |  |
| 4 | 22.1232 | 2.9 | 1.60311 / 60.7 | element 3 |
| 5 | 71.7507 | d5 | air |  |
| 6 | 100.2516 | 0.9 | 1.834 / 37.16 | element 4 |
| 7 | 6.6206 | 2.5 | air |  |
| 8 | -8.8402 | 0.8 | 1.6223 / 53.2 | element 5 |
| 9 | 9.865 | 2.4 | 1.84666 / 23.78 | element 6 |
| 10 | -51.6671 | d10 | air |  |
| 11 | 14.295 | 2.2 | 1.58913 / 60.97 | element 7, asphere |
| 12 | -43.2848 | 0.6 | air |  |
| 13 | infinity | 1.4 | air | stop |
| 14 | 10.4076 | 3 | 1.62374 / 47.1 | element 8 |
| 15 | -24.0926 | 0.15 | air |  |
| 16 | 71.1257 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 7.0558 | d17 | air |  |
| 18 | 10.586 | 2.2 | 1.58913 / 60.97 | element 10, asphere |
| 19 | -52.7672 | d19 | air |  |
| 20 | infinity | 1.6 | 1.51633 / 64.15 |  |
| 21 | infinity | 4.4 | 1.54771 / 62.83 |  |
| 22 | infinity | 0.5 | air |  |
| 23 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 24 | infinity | 1.16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.82E-04 | -2.3816E-06 | 1.5287E-08 |
| 18 | 0 | -4.5037E-05 | -8.2357E-06 | 2.4085E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 18.38 | mm | 0.0735 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
