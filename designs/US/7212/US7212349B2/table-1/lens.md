# Zoom lens, 7 elements, 7.73 to 25.5 mm, f/2.83 to 5.56

- lens: US7212349B2/table-1
- source: US7212349B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.73 to 25.5
- f_number: 2.83 to 5.56
- half_field_deg: 32.9 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 7.73 to 25.5 mm at f/2.83 to 5.56, with a half field of 32.9
to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 7.73 | 2.83 | 32.9 | 19.1488 | 6.0246 | 1.829809 |
| 2 | 14 | 3.79 | 18.7 | 8.1969 | 12.6944 | 1.829695 |
| 3 | 25.5 | 5.56 | 10.5 | 2.1165 | 24.9179 | 1.829351 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.9089 | 1.5 | 1.8047 / 40.95 | element 1 |
| 2 | 6.4325 | 2.2 | air | asphere |
| 3 | 11.3632 | 2.2 | 1.84666 / 23.78 | element 2 |
| 4 | 34.1057 | d4 | air |  |
| 5 | infinity | 0.4 | air |  |
| 6 | 9.3771 | 2.2 | 1.589129 / 61.25 | element 3, stop, asphere |
| 7 | -66.5953 | 0.1 | air | asphere |
| 8 | 8.0586 | 2.6 | 1.6968 / 55.52 | element 4 |
| 9 | -12.6511 | 0.8 | 1.720467 / 34.71 | element 5 |
| 10 | 4.9389 | 0.95 | air |  |
| 11 | 129.8429 | 1.3 | 1.48749 / 70.23 | element 6 |
| 12 | -26.0946 | d12 | air |  |
| 13 | 31.657 | 1.95 | 1.51633 / 64.14 | element 7 |
| 14 | -31.657 | 2.9565 | air |  |
| 15 | infinity | 2 | 1.54437 / 70.51 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.3367 | -1.4462E-04 | -1.6486E-06 | -2.7927E-08 | -6.7978E-10 |
| 6 | -0.5041 | -1.0249E-05 | -4.0729E-07 | -2.4808E-08 | -1.4698E-09 |
| 7 | 36.1078 | 6.137E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.73 | mm | 0.0309 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 14 | mm | 0.056 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 25.5 | mm | 0.102 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
