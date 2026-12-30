# Vari-focal lens, 7 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-16
- source: US5157550A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.8 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 1 aspheric surface. The focal length is 7 to 21 mm at f/2.8, with a half field of 30.8
to 10.8 degrees. The table gives 3 positions. The index of one lens changes along the axis.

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

| position | focal length | F-number | half field (deg) | d3 | d6 | d8 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 7 | 2.8 | 30.8 | 37.657 | 0.8 | 1 | 15.51778 |
| 2 | 12 | 2.8 | not given | 17.243 | 9.981 | 12.233 | 15.51775 |
| 3 | 21 | 2.8 | 10.8 | 9.643 | 1 | 28.815 | 15.51743 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.9412 | 5 | 1.72825 / 28.46 | asphere |
| 2 | -30.3723 | 1.354 | 1.72916 / 54.68 |  |
| 3 | 14.5954 | d3 | air |  |
| 4 | 27.8206 | 4 | 1.72916 / 54.68 |  |
| 5 | -30.739 | 1 | 1.80518 / 25.43 |  |
| 6 | 74.0377 | d6 | air |  |
| 7 | 31.4645 | 3 | 1.6779 / 55.33 |  |
| 8 | -72.9945 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | -5.1865 | 0.8166 | 1.7847 / 26.22 |  |
| 11 | -7.4061 | 0.7144 | air |  |
| 12 | -36.974 | 1.5 | gradient 1 |  |
| 13 | -8.7238 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -8.3099E-06 | 8.8654E-09 | -5.8282E-11 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.75 |
| 1 | 0.5875618 | N01 | 5.1935E-02 |
| 1 | 0.5875618 | N02 | -1.1741E-02 |
| 1 | 0.6562725 | N00 | 1.74493 |
| 1 | 0.6562725 | N01 | 5.1671E-02 |
| 1 | 0.6562725 | N02 | -1.1575E-02 |
| 1 | 0.4861327 | N00 | 1.76191 |
| 1 | 0.4861327 | N01 | 5.2556E-02 |
| 1 | 0.4861327 | N02 | -1.213E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index of the gradient glass as N0 + N1 x + N2 x² from the front vertex on
  (standard point x_0 = 0).
- Misprint corrected: radius 6 is printed -74.0377. With +74.0377 the three printed focal lengths
  come out to four digits with one image distance; with the minus sign they are 16 to 68 percent
  off.
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
