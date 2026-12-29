# Zoom lens, 10 elements, 39.29 to 164.905 mm, f/4.95 to 12.88

- lens: US6433940B1/embodiment-10
- source: US6433940B1
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.29 to 164.905
- f_number: 4.95 to 12.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 10 elements
and 2 aspheric surfaces. The focal length is 39.29 to 164.905 mm at f/4.95 to 12.88. The table gives
3 positions.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d18 |
|---|---|---|---|---|---|---|
| 1 | 39.2901 | 4.95 | not given | 3.4214 | 14.55169 | 8.39751 |
| 2 | 80.99964 | 7.56 | not given | 12.38821 | 7.39524 | 31.47837 |
| 3 | 164.90506 | 12.88 | not given | 16.45077 | 3.27562 | 78.2821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.4813 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -72.0162 | 0.15 | air |  |
| 3 | 23.9772 | 3.8 | 1.497 / 81.54 | element 2 |
| 4 | -290.6726 | d4 | air |  |
| 5 | -21.2421 | 1.45 | 1.834 / 37.16 | element 3 |
| 6 | 11.5296 | 3.55 | 1.72825 / 28.46 | element 4 |
| 7 | 96.4682 | 0.12 | air |  |
| 8 | 19.4334 | 3.8916 | 1.80809 / 22.76 | element 5 |
| 9 | 15.9101 | 3 | 1.51742 / 52.43 | element 6 |
| 10 | -63.2316 | 0.15 | air |  |
| 11 | 28.6858 | 2.45 | 1.51633 / 64.14 | element 7 |
| 12 | -20.4382 | 0.5 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | -19.3623 | 0.15 | 1.52288 / 52.5 | element 8, asphere |
| 15 | -28.3069 | 2.3 | 1.80809 / 22.76 | element 9 |
| 16 | -18.3891 | 3.2463 | air |  |
| 17 | -9.7 | 1.6 | 1.72916 / 54.68 | element 10 |
| 18 | -59.3087 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.708 | 4.9153E-05 | -1.4374E-08 | 8.6252E-11 | 9.4428E-11 |
| 14 | -10.9468 | -7.3774E-05 | 2.4231E-06 | -1.4086E-08 | 1.2143E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.2901 | mm | 0.157 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 80.99964 | mm | 0.324 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 164.90506 | mm | 0.66 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
