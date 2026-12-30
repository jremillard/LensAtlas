# Zoom lens, 5 elements, 7.2 to 20.9 mm, f/3.68 to 5.77

- lens: US6025961A/embodiment-9
- source: US6025961A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.2 to 20.9
- f_number: 3.68 to 5.77
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 3 aspheric surfaces. The focal length is 7.2 to 20.9 mm at f/3.68 to 5.77. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 7.2 | 3.68 | not given | 21.219 | 3 | 10.444739 |
| 2 | 12.3 | 4.45 | not given | 10.056 | 8.546 | 10.443566 |
| 3 | 20.9 | 5.77 | not given | 3.5 | 17.985 | 10.430904 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.783 | 1.62 | 1.76743 / 49.48 | element 1, asphere |
| 2 | 5.977 | 2.9 | air |  |
| 3 | 8.241 | 2.28 | 1.80518 / 25.46 | element 2 |
| 4 | 11.19 | d4 | air |  |
| 5 | infinity | 1.5 | air | stop |
| 6 | 6.65 | 2.965 | 1.48749 / 70.44 | element 3 |
| 7 | -105.715 | 1.853 | air |  |
| 8 | -31.543 | 1.716 | 1.84506 / 23.66 | element 4 |
| 9 | 43.219 | 0.668 | air |  |
| 10 | -193.216 | 2.329 | 1.51823 / 58.96 | element 5, asphere |
| 11 | -11.74 | d11 | air | asphere |
| 12 | infinity | 4 | 1.5168 / 64.2 |  |
| 13 | infinity | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.3182E-04 | 3.056E-07 | 2.1859E-08 | -3.6833E-10 | 2.7186E-12 |
| 10 | 0 | -1.6031E-03 | -7.7021E-05 | -1.5952E-06 | 1.5892E-07 | 4.3611E-09 |
| 11 | 0 | -5.8651E-04 | -5.4302E-05 | 2.3793E-06 | -1.9977E-07 | 1.669E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 12.3 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 20.9 | mm | 0.0836 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
