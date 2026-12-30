# Vari-focal lens, 7 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-15
- source: US5157550A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.6 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 2 aspheric surfaces. The focal length is 7 to 21 mm at f/2.8, with a half field of
30.6 to 10.5 degrees. The table gives 3 positions. The index of one lens changes along the axis.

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

| position | focal length | F-number | half field (deg) | d3 | d6 | d9 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.6 | 33.425 | 0.8 | 1 | 18.60722 |
| 2 | 12 | 2.8 | not given | 17.44 | 7.608 | 10.176 | 18.59764 |
| 3 | 21 | 2.8 | 10.5 | 9.185 | 1 | 25.04 | 18.60512 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.3354 | 5 | 1.72825 / 28.46 | asphere |
| 2 | -23.5106 | 1.354 | 1.72916 / 54.68 |  |
| 3 | 13.3524 | d3 | air |  |
| 4 | 36.0981 | 4 | 1.72916 / 54.68 |  |
| 5 | -22.6014 | 1 | 1.80518 / 25.43 |  |
| 6 | -202.3434 | d6 | air |  |
| 7 | 56.822 | 1.8 | 1.6779 / 55.34 | part in front of the standard point |
| 8 | infinity | 1.2 | gradient 1 | standard point, not a real surface |
| 9 | -35.3656 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | -5.1585 | 0.8166 | 1.7847 / 26.22 |  |
| 12 | -14.0411 | 0.7144 | air |  |
| 13 | -27.4174 | 1.5 | 1.7859 / 44.18 |  |
| 14 | -6.0706 | d14 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -4.9075E-08 | 1.4549E-07 | -4.5073E-10 |
| 14 | 0 | 3.1357E-04 | 4.927E-07 | 2.689E-07 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.6779 |
| 1 | 0.5875618 | N01 | 4.5648E-03 |
| 1 | 0.5875618 | N02 | -1.9451E-02 |
| 1 | 0.6562725 | N00 | 1.67418 |
| 1 | 0.6562725 | N01 | 4.5648E-03 |
| 1 | 0.6562725 | N02 | -1.9344E-02 |
| 1 | 0.4861327 | N00 | 1.68643 |
| 1 | 0.4861327 | N01 | 4.5648E-03 |
| 1 | 0.4861327 | N02 | -1.9696E-02 |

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
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
