# Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.35

- lens: US7079328B2/embodiment-4
- source: US7079328B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 5.35
- half_field_deg: 29.43 to 9.72
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 5.35, with a half
field of 29.43 to 9.72 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.435 | 13.4631 | 3 | 3.2164 |
| 2 | 9.699 | 3.936 | 17 | 7.5206 | 3.7365 | 8.4225 |
| 3 | 16.8 | 5.353 | 9.72 | 2 | 8.5914 | 9.0882 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.75 | 8.3 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 1.22 | air |  |
| 3 | -5.35 | 1.1 | 1.7 / 48.1 | element 2, asphere |
| 4 | -33.69 | 1.56 | 1.7552 / 27.5 | element 3 |
| 5 | -9.87 | d5 | air |  |
| 6 | infinity | 0 | air | stop |
| 7 | 13.26 | 1.58 | 1.6204 / 60.3 | element 4, asphere |
| 8 | -16.59 | 0.1 | air |  |
| 9 | 6.22 | 2.04 | 1.4875 / 70.2 | element 5 |
| 10 | -20.99 | 0.1 | air |  |
| 11 | 18.85 | 1.1 | 1.7552 / 27.5 | element 6 |
| 12 | 4.41 | d12 | air |  |
| 13 | 15.61 | 1.3 | 1.744 / 44.8 | element 7 |
| 14 | 6.41 | d14 | air |  |
| 15 | 26.05 | 2.3 | 1.5182 / 58.9 | element 8 |
| 16 | -6.28 | 0.16 | air | asphere |
| 17 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 18 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 19 | infinity | 0.3 | air |  |
| 20 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 21 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.507E-04 | -1.8114E-06 | 2.4842E-08 |
| 3 | 0 | 8.7085E-06 | 1.9425E-06 | 4.8464E-07 |
| 7 | 0 | -5.7107E-04 | -1.135E-06 | -1.5046E-07 |
| 16 | 0 | 1.4347E-03 | -1.7252E-05 | 4.0451E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
