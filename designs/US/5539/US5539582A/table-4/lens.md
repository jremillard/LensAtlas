# Zoom lens, 7 elements, 36 to 101.8 mm, f/4.1 to 8.2

- lens: US5539582A/table-4
- source: US5539582A
- example: Table 4, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 101.8
- f_number: 4.1 to 8.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 36 to 101.8 mm at f/4.1 to 8.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d5 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.1 | not given | 12.174 | 6 | 12.994 | 12.595228 |
| 2 | 60.6 | 6.1 | not given | 6.241 | 6 | 5.886 | 36.162287 |
| 3 | 101.8 | 8.2 | not given | 2.3 | 0.6 | 3.1 | 65.804374 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 120.758 | 1.1 | 1.72 / 50.31 | element 1 |
| 2 | 16.837 | 1.85 | air |  |
| 3 | 18.292 | 4 | 1.68893 / 31.16 | element 2 |
| 4 | 41.695 | d4 | air |  |
| 5 | infinity | d5 | air |  |
| 6 | 14.104 | 4.5 | 1.60311 / 60.74 | element 3, asphere |
| 7 | -1064.248 | 0.5 | air | asphere |
| 8 | -83.533 | 4 | 1.84666 / 23.82 | element 4 |
| 9 | 18.197 | 1.3 | air |  |
| 10 | 32.23 | 3.65 | 1.65446 / 33.86 | element 5 |
| 11 | -20.465 | 1.65 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -61.538 | 3.75 | 1.5834 / 30.23 | element 6, asphere |
| 14 | -17.443 | 2.45 | air |  |
| 15 | -11.413 | 1 | 1.744 / 44.93 | element 7 |
| 16 | -119.322 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.349E-05 | 5.7968E-07 | -2.8297E-08 | 5.8215E-10 | -4.3174E-12 |
| 7 | 0 | 4.3054E-05 | 4.2251E-07 | -2.4463E-08 | 6.4551E-10 | -5.7864E-12 |
| 13 | 0 | 4.6482E-05 | -1.6344E-07 | 9.1403E-09 | -8.9265E-11 | 4.5987E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 60.6 | mm | 0.242 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 101.8 | mm | 0.407 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
