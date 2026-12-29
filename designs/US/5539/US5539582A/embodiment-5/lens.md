# Zoom lens, 7 elements, 39.1 to 101.9 mm, f/4.5 to 8.5

- lens: US5539582A/embodiment-5
- source: US5539582A
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 101.9
- f_number: 4.5 to 8.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 4
aspheric surfaces. The focal length is 39.1 to 101.9 mm at f/4.5 to 8.5. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 39.1 | 4.5 | not given | 19.07 | 5.154 | 11.893 | 13.23356 |
| 2 | 60.6 | 6.4 | not given | 11.944 | 5.154 | 5.893 | 32.759295 |
| 3 | 101.9 | 8.5 | not given | 2.1 | 1.154 | 2.5 | 61.464659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.106 | 1.55 | 1.744 / 44.93 | element 1 |
| 2 | 16.547 | 1.1 | air |  |
| 3 | 17.43 | 5.5 | 1.65446 / 33.72 | element 2 |
| 4 | 51.215 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 13.569 | 3.65 | 1.62041 / 60.29 | element 3, asphere |
| 7 | -1049.395 | 0.323 | air | asphere |
| 8 | -1032.791 | 3.55 | 1.84666 / 23.82 | element 4 |
| 9 | 13.188 | 0.8 | air |  |
| 10 | 28.688 | 3 | 1.67339 / 29.25 | element 5 |
| 11 | -22.31 | 1 | air | asphere |
| 12 | infinity | d12 | air | stop |
| 13 | -46.503 | 3.8 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -17.1 | 2.6 | air |  |
| 15 | -11.781 | 1.594 | 1.72 / 50.31 | element 7 |
| 16 | -199.744 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -9.3063E-05 | -1.0854E-06 | -1.7008E-08 | -3.1903E-10 | -3.7656E-12 |
| 7 | 0 | -8.705E-05 | -1.3431E-06 | -2.4187E-08 | -8.8723E-11 | 1.4126E-14 |
| 11 | 0 | -1.5039E-05 | 5.1153E-07 | -1.1113E-08 | -1.2675E-10 | -7.9311E-13 |
| 13 | 0 | 4.286E-05 | -3.3337E-07 | 1.3916E-08 | -1.3735E-10 | 6.0406E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
