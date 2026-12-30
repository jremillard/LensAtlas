# Vari-focal lens, 7 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-13
- source: US5157550A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.05 to 10.35
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 2 aspheric surfaces. The focal length is 7 to 21 mm at f/2.8, with a half field of
30.05 to 10.35 degrees. The table gives 3 positions. The index of one lens changes along the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.05 | 32.953 | 0.8 | 1 | 14.04819 |
| 2 | 12 | 2.8 | not given | 9.582 | 12.6 | 12.571 | 14.0482 |
| 3 | 21 | 2.8 | 10.35 | 6.053 | 1 | 27.701 | 14.04787 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.4307 | 6 | 1.72825 / 28.46 |  |
| 2 | -38.1429 | 0.354 | 1.72916 / 54.66 | part in front of the standard point |
| 3 | infinity | 1 | gradient 1 | standard point, not a real surface |
| 4 | 13.6862 | d4 | air |  |
| 5 | 20.0152 | 5 | 1.72916 / 54.68 |  |
| 6 | -61.2722 | 1 | 1.80518 / 25.43 |  |
| 7 | 29.7032 | d7 | air |  |
| 8 | 30.1905 | 3 | 1.6779 / 55.33 | asphere |
| 9 | -45.0497 | d9 | air |  |
| 10 | infinity | 2 | air | stop |
| 11 | -4.3103 | 0.8166 | 1.7847 / 26.22 |  |
| 12 | -10.9014 | 0.7144 | air |  |
| 13 | -87.0369 | 1.9 | 1.7859 / 44.18 |  |
| 14 | -5.6801 | d14 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | -4.8707E-06 | 2.1028E-08 | -2.0524E-10 |
| 14 | 0 | 4.058E-04 | 1.8535E-05 | -1.3378E-07 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.72916 |
| 1 | 0.5875618 | N01 | -7.0474E-03 |
| 1 | 0.5875618 | N02 | -2.0092E-03 |
| 1 | 0.6562725 | N00 | 1.7251 |
| 1 | 0.6562725 | N01 | -7.0082E-03 |
| 1 | 0.6562725 | N02 | -1.998E-03 |
| 1 | 0.4861327 | N00 | 1.73844 |
| 1 | 0.4861327 | N01 | -7.1371E-03 |
| 1 | 0.4861327 | N02 | -2.0348E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index of the gradient glass from a "standard point" x_0 on: N0 + N1 x + N2 x²
  + ..., with x measured from that point. Its formula is an image in the text. All printed focal
  lengths come out to four digits, with one image distance at every position, if the glass in front
  of the standard point has the constant index N0. The lens is therefore given in two parts with a
  flat surface at the standard point, which is not a real surface.
- Misprint corrected: the standard point is printed as x_0 = 1. With 0.3540, the value of
  embodiments 10 to 12 which have the same glass and thickness, all three focal lengths come out to
  four digits; with 1 they are 0.7 to 1.3 percent off.
- Misprint corrected: A8 of the last surface is printed +0.13378E-06. With the minus sign, as in
  embodiment 12, the light on the axis comes together 2.7 times better at every position.
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
