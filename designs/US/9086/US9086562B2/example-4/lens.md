# Zoom lens, 14 elements, 28.84 to 72.75 mm, f/4.12

- lens: US9086562B2/example-4
- source: US9086562B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 72.75
- f_number: 4.12
- half_field_deg: 37.33 to 15.87
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup unit". It has 14
elements and 7 aspheric surfaces. The focal length is 28.84 to 72.75 mm at f/4.12, with a half field
of 37.33 to 15.87 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d12 | d22 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 4.12 | 37.33 | 1 | 15.059 | 6.419 | 7.198 | 26.058 |
| 2 | 45.5 | 4.12 | 24.58 | 15.544 | 6.673 | 5.821 | 7.795 | 33.214 |
| 3 | 72.75 | 4.12 | 15.87 | 27.008 | 1.5 | 2 | 11.616 | 47.652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.299 | 1.8 | 1.85505 / 23.78 | element 1 |
| 2 | 34.36 | 9.499 | 1.59489 / 68.62 | element 2 |
| 3 | 157.374 | d3 | air |  |
| 4 | 70.751 | 0.08 | 1.5529 / 45 | element 3, asphere |
| 5 | 57.333 | 1.2 | 1.7469 / 49.22 | element 4 |
| 6 | 12.936 | 7.115 | air |  |
| 7 | -110.542 | 0.9 | 1.80932 / 39.64 | element 5 |
| 8 | 68.057 | 0.5 | air |  |
| 9 | 33.413 | 3.284 | 1.85505 / 23.78 | element 6 |
| 10 | -86.602 | 1.082 | air |  |
| 11 | -31.26 | 0.9 | 1.81081 / 40.73 | element 7, asphere |
| 12 | -74.085 | d12 | air |  |
| 13 | 190.058 | 2.413 | 1.59412 / 67.02 | element 8, asphere |
| 14 | -37.646 | 2.5 | air | asphere |
| 15 | infinity | 1.5 | air | stop |
| 16 | 17.031 | 3.065 | 1.59489 / 68.62 | element 9 |
| 17 | 23.462 | 4.305 | air |  |
| 18 | -41.951 | 0.8 | 1.91048 / 31.31 | element 10 |
| 19 | 20.801 | 2.916 | 1.56605 / 60.83 | element 11 |
| 20 | 2967.397 | 1.708 | air |  |
| 21 | 30.335 | 5.837 | 1.6998 / 55.46 | element 12, asphere |
| 22 | -20.841 | d22 | air | asphere |
| 23 | 251.633 | 1.362 | 1.65222 / 33.84 | element 13 |
| 24 | -748.375 | 0.7 | 1.59412 / 67.02 | element 14 |
| 25 | 28.341 | d25 | air | asphere |
| 26 | infinity | 0.8 | 1.51872 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 9.5054E-06 | -3.4642E-08 | 7.7612E-11 | -1.6574E-13 |
| 11 | 0 | 6.7288E-06 | 5.4614E-08 | -3.6404E-10 | 2.3257E-12 |
| 13 | 0 | -2.1186E-05 | -7.3634E-08 | 1.6904E-09 | -1.1643E-11 |
| 14 | 0 | -1.7597E-05 | -5.0603E-08 | 1.3252E-09 | -9.7048E-12 |
| 21 | 0 | -2.9294E-05 | 8.1602E-08 | -5.0867E-10 | 1.0618E-12 |
| 22 | 0 | 1.7459E-05 | 1.18E-08 | -5.7438E-11 | -3.0424E-13 |
| 25 | 0 | -2.9057E-06 | 1.1449E-08 | 1.9896E-10 | -1.0878E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 45.5 | mm | 0.182 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 72.75 | mm | 0.291 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
