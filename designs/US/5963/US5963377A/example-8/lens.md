# Zoom lens, 14 elements, 5.1 to 14.5 mm, f/3.6 to 4.6

- lens: US5963377A/example-8
- source: US5963377A
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1 to 14.5
- f_number: 3.6 to 4.6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking optical system for video shooting". It has
14 elements and 2 aspheric surfaces. The focal length is 5.1 to 14.5 mm at f/3.6 to 4.6. The table
gives 3 positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d14 | d18 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1 | 3.6 | not given | 14.789 | 0.124 | 0.881 | 0.5 | 0.499448 |
| 2 | 8.8 | 3.96 | not given | 4.776 | 0.689 | 1.02 | 1.886 | 0.497233 |
| 3 | 14.5 | 4.6 | not given | 0.1 | 1.51 | 0.407 | 3.716 | 0.496619 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.854 | 0.16 | 1.7725 / 49.77 | element 1 |
| 2 | 5.77 | 1.042 | air | asphere |
| 3 | 10.89 | 0.16 | 1.80741 / 31.59 | element 2 |
| 4 | 10.646 | 0.1 | air |  |
| 5 | 10.738 | 0.16 | 1.7725 / 49.77 | element 3 |
| 6 | 7.772 | 0.623 | air |  |
| 7 | 7.776 | 0.854 | 1.84666 / 23.83 | element 4 |
| 8 | 14.154 | d8 | air |  |
| 9 | 6.775 | 0.16 | 1.834 / 37.05 | element 5 |
| 10 | 3.433 | 1.228 | 1.6968 / 56.47 | element 6 |
| 11 | -9.445 | 0.16 | 1.75 / 25.14 | element 7 |
| 12 | -68.305 | 0.1 | air |  |
| 13 | 4.158 | 1.88 | 1.618 / 63.39 | element 8 |
| 14 | 4.709 | d14 | air |  |
| 15 | infinity | 0.151 | air | stop |
| 16 | -11.068 | 0.321 | 1.80518 / 25.43 | element 9 |
| 17 | -3.57 | 0.16 | 1.7495 / 50 | element 10 |
| 18 | 5.723 | d18 | air |  |
| 19 | 6.511 | 1.051 | 1.671 / 51.73 | element 11 |
| 20 | -4.877 | 0.1 | air |  |
| 21 | 6.831 | 0.73 | 1.67 / 57.07 | element 12 |
| 22 | 56.469 | 0.406 | air |  |
| 23 | -3.881 | 0.16 | 1.7552 / 27.51 | element 13 |
| 24 | 19.942 | d24 | air |  |
| 25 | infinity | 4 | 1.5168 / 64.2 |  |
| 26 | infinity | 0.5 | air |  |
| 27 | infinity | 2 | 1.5168 / 64.2 | element 14 |
| 28 | -4 | d28 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | -1.9255E-04 | -1.2851E-05 | 2.6328E-07 | -6.077E-09 | -3.6334E-10 |
| 28 | 0 | 1.5312E-05 | -1.4818E-03 | 6.4907E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.051 | printed | lens table of Example 8 in text.md |
| f_3 | focal length | position 3 | 14.5 | mm | 0.058 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
