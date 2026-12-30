# Zoom lens, 18 elements, 10.5 to 21 mm, f/3

- lens: US9329372B2/embodiment-3
- source: US9329372B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.5 to 21
- f_number: 3
- half_field_deg: 55.97 to 36.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 3 aspheric surfaces. The focal length is 10.5 to 21 mm at f/3,
with a half field of 55.97 to 36.52 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d17 | d20 |
|---|---|---|---|---|---|---|
| 1 | 10.5 | 3 | 55.97 | 16.97 | 1.17 | 18.4 |
| 2 | 15.23 | 3 | 45.61 | 10.07 | 14.83 | 11.64 |
| 3 | 21 | 3 | 36.52 | 6.06 | 28.49 | 1.98 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 98.81978 | 2.565 | 1.772499 / 49.6 | element 1, asphere |
| 2 | 24.49801 | 14.92817 | air |  |
| 3 | 53.43399 | 1.71 | 1.696797 / 55.53 | element 2 |
| 4 | 19.10829 | 13.55157 | air |  |
| 5 | -52.94064 | 1.71 | 1.696797 / 55.53 | element 3 |
| 6 | 37.8524 | 0.19983 | air |  |
| 7 | 34.7256 | 4.5258 | 1.85478 / 24.8 | element 4 |
| 8 | 107.9196 | 1.94919 | air |  |
| 9 | 55.04475 | 6.2776 | 1.48749 / 70.23 | element 5 |
| 10 | -54.00646 | 0.19202 | air |  |
| 11 | -635.45495 | 1.71 | 1.834 / 37.16 | element 6 |
| 12 | 61.63147 | d12 | air |  |
| 13 | 32.18839 | 10.47861 | 1.48749 / 70.23 | element 7 |
| 14 | -30.04932 | 1.2 | 1.84666 / 23.78 | element 8 |
| 15 | -45.19363 | 0.2 | air |  |
| 16 | 113.36465 | 4.94151 | 1.583126 / 59.38 | element 9, asphere |
| 17 | -71.25404 | d17 | air | asphere |
| 18 | -66.26307 | 1 | 1.882997 / 40.76 | element 10 |
| 19 | 21.28891 | 3.42625 | 1.808095 / 22.76 | element 11 |
| 20 | 104.96393 | d20 | air |  |
| 21 | infinity | 3.00972 | air | stop |
| 22 | 23.82123 | 3.99006 | 1.58913 / 61.14 | element 12 |
| 23 | -148.75008 | 0.61888 | air |  |
| 24 | -55.41955 | 1 | 2.00069 / 25.46 | element 13 |
| 25 | 25.04187 | 4.31536 | 1.92286 / 18.9 | element 14 |
| 26 | -45.94351 | 0.2 | air |  |
| 27 | -59.27785 | 1 | 1.800999 / 34.97 | element 15 |
| 28 | 23.9416 | 5.46854 | 1.496999 / 81.54 | element 16 |
| 29 | -25.17361 | 3.75678 | air |  |
| 30 | 56.21741 | 4.98165 | 1.496999 / 81.54 | element 17 |
| 31 | -18.16856 | 1 | 1.85478 / 24.8 | element 18 |
| 32 | -54.44478 | 41.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.06357E-06 | -7.33504E-09 | 9.49818E-12 | -6.69349E-15 | 2.48987E-18 |
| 16 | 0 | -1.73308E-05 | 3.37473E-08 | -2.63337E-10 | 9.40008E-13 | -9.53132E-16 |
| 17 | 0 | -1.03271E-05 | 4.81257E-08 | -3.14294E-10 | 1.21513E-12 | -1.47785E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.5 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.28 | mm | 0.165 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 15.23 | mm | 0.0609 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 41.28 | mm | 0.165 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.28 | mm | 0.165 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
