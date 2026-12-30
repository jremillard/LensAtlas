# Zoom lens, 11 elements, 6.5 to 24 mm, f/3.6 to 4.72

- lens: US8055126B2/embodiment-1
- source: US8055126B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.5 to 24
- f_number: 3.6 to 4.72
- half_field_deg: 31.98 to 8.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, image capture apparatus, and method for
controlling zoom lens". It has 11 elements and 6 aspheric surfaces. The focal length is 6.5 to 24 mm
at f/3.6 to 4.72, with a half field of 31.98 to 8.87 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d18 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.5 | 3.6 | 31.98 | 0.4 | 6.902 | 7.477 | 1.675 | 1.993163 |
| 2 | 12.37 | 3.96 | 16.99 | 4.178 | 3.124 | 4.366 | 4.786 | 2.012823 |
| 3 | 24 | 4.72 | 8.87 | 6.902 | 0.4 | 1.037 | 8.115 | 1.980598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.9825 | 0.6 | 1.92286 / 20.9 | element 1 |
| 2 | 9.4077 | 1.8 | air |  |
| 3 | infinity | 7.8 | 1.90366 / 31.3 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 12.2493 | 2.173 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -17.5388 | d6 | air | asphere |
| 7 | -50 | 0.65 | 1.85135 / 40.1 | element 3, asphere |
| 8 | 5.9975 | 0.826 | air | asphere |
| 9 | -24.8904 | 0.4 | 1.7859 / 43.9 | element 4 |
| 10 | 7.0507 | 1.354 | 1.92286 / 20.9 | element 5 |
| 11 | 41.7324 | d11 | air |  |
| 12 | 12.1611 | 1.3 | 1.6935 / 53.2 | element 6, asphere |
| 13 | -50.0372 | 0.2 | air |  |
| 14 | infinity | 1.5 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 14.9686 | 2.072 | 1.58313 / 59.5 | element 7, asphere |
| 17 | -5.9077 | 0.4 | 1.90366 / 31.3 | element 8 |
| 18 | -10.1355 | d18 | air |  |
| 19 | 9.51 | 0.4 | 1.90366 / 31.3 | element 9 |
| 20 | 5.7169 | 1.7 | air |  |
| 21 | 7.6231 | 1.71 | 1.48749 / 70.4 | element 10 |
| 22 | -139.4932 | 0.75 | air |  |
| 23 | 50 | 0.4 | 1.84666 / 23.8 | element 11 |
| 24 | 14.5022 | 7.512 | air |  |
| 25 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.42042E-05 | -1.88305E-06 | 5.0945E-09 | -8.56261E-10 |
| 6 | 0 | 1.26966E-04 | -3.65682E-06 | 8.65671E-08 | -2.01355E-09 |
| 7 | 0 | -3.00749E-03 | 4.05466E-04 | -2.83892E-05 | 8.2942E-07 |
| 8 | 0 | -3.96463E-03 | 4.67852E-04 | -3.45251E-05 | 1.06167E-06 |
| 12 | 0 | -2.36511E-04 | 7.43299E-07 | 1.93594E-07 | -1.25144E-08 |
| 16 | 0 | -9.92307E-05 | 3.73471E-06 | -5.81173E-08 | 5.31392E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.5 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 12.37 | mm | 0.0495 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
