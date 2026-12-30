# Vari-focal lens, 7 elements, 6 to 18 mm, f/2.8

- lens: US5157550A/embodiment-18
- source: US5157550A
- example: Embodiment 18, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 18
- f_number: 2.8
- half_field_deg: 34.5 to 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 1 aspheric surface. The focal length is 6 to 18 mm at f/2.8, with a half field of 34.5
to 12.2 degrees. The table gives 3 positions. The index of one lens changes along the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d9 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 34.5 | 36.361 | 0.8 | 1 | 3.187 | 13.12121 |
| 2 | 11 | 2.8 | not given | 12.29 | 15.308 | 9.565 | 1.58 | 14.73421 |
| 3 | 18 | 2.8 | 12.2 | 8.715 | 1 | 19.59 | 1.667 | 14.64738 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.1995 | 5 | 1.72825 / 28.46 | asphere |
| 2 | -56.3813 | 1.354 | 1.72916 / 54.68 |  |
| 3 | 10.586 | d3 | air |  |
| 4 | 23.7412 | 4 | 1.72916 / 54.68 |  |
| 5 | -28.1459 | 1 | 1.80518 / 25.43 |  |
| 6 | 95.2637 | d6 | air |  |
| 7 | 48.6287 | 3 | 1.6779 / 55.33 |  |
| 8 | -29.3623 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -5.3962 | 0.8166 | 1.7847 / 26.22 |  |
| 11 | -6.9328 | 0.7144 | air |  |
| 12 | -31.5541 | 1.5 | gradient 1 |  |
| 13 | -9.6134 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.6853E-05 | 1.1041E-08 | 1.9056E-12 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.7 |
| 1 | 0.5875618 | N01 | 5E-02 |
| 1 | 0.5875618 | N02 | -8E-03 |
| 1 | 0.6562725 | N00 | 1.69527 |
| 1 | 0.6562725 | N01 | 4.9963E-02 |
| 1 | 0.6562725 | N02 | -7.8805E-03 |
| 1 | 0.4861327 | N00 | 1.71111 |
| 1 | 0.4861327 | N01 | 5.0088E-02 |
| 1 | 0.4861327 | N02 | -8.2805E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | table |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | table |
| f_3 | focal length | position 3 | 18 | mm | 0.072 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index of the gradient glass as N0 + N1 x + N2 x² from the front vertex on
  (standard point x_0 = 0).
- The space behind the stop changes as well (D4), so the stop does not move with the last group.
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
