# Vari-focal lens, 8 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-11
- source: US5157550A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30 to 10.3
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 8
elements with spherical surfaces only. The focal length is 7 to 21 mm at f/2.8, with a half field of
30 to 10.3 degrees. The table gives 3 positions. The index of two lenses changes along the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d9 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30 | 34.115 | 0.8 | 1 | 12.23773 |
| 2 | 12 | 2.8 | not given | 4.02 | 18.3 | 13.595 | 12.23774 |
| 3 | 21 | 2.8 | 10.3 | 5.874 | 1 | 29.041 | 12.23785 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.6298 | 6 | 1.72825 / 28.46 |  |
| 2 | -35.4513 | 0.354 | 1.72916 / 54.66 | part in front of the standard point |
| 3 | infinity | 1 | gradient 1 | standard point, not a real surface |
| 4 | 15.4008 | d4 | air |  |
| 5 | 32.0886 | 5 | 1.72916 / 54.68 |  |
| 6 | -30.5394 | 1 | 1.80518 / 25.43 |  |
| 7 | 58.6554 | d7 | air |  |
| 8 | 27.6425 | 5 | 1.6779 / 55.33 |  |
| 9 | -51.1308 | d9 | air |  |
| 10 | 10.396 | 1 | 1.68893 / 31.08 |  |
| 11 | 11.9584 | 1 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | -4.4818 | 0.8166 | 1.7847 / 26.22 |  |
| 14 | -8.3167 | 0.7144 | air |  |
| 15 | -17.9282 | 1.5 | gradient 2 |  |
| 16 | -5.8801 | d16 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.72916 |
| 1 | 0.5875618 | N01 | -7.6779E-03 |
| 1 | 0.5875618 | N02 | -1.8006E-03 |
| 1 | 0.6562725 | N00 | 1.7251 |
| 1 | 0.6562725 | N01 | -7.6352E-03 |
| 1 | 0.6562725 | N02 | -1.7906E-03 |
| 1 | 0.4861327 | N00 | 1.73844 |
| 1 | 0.4861327 | N01 | -7.7756E-03 |
| 1 | 0.4861327 | N02 | -1.8236E-03 |
| 2 | 0.5875618 | N00 | 1.7 |
| 2 | 0.5875618 | N01 | 7.3665E-02 |
| 2 | 0.5875618 | N02 | 5.2192E-03 |
| 2 | 0.6562725 | N00 | 1.69527 |
| 2 | 0.6562725 | N01 | 7.3167E-02 |
| 2 | 0.6562725 | N02 | 5.1839E-03 |
| 2 | 0.4861327 | N00 | 1.71111 |
| 2 | 0.4861327 | N01 | 7.4834E-02 |
| 2 | 0.4861327 | N02 | 5.302E-03 |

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
- The gradient glass of the last lens starts at its front vertex (x_0 = 0).
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
