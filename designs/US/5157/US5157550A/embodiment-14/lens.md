# Vari-focal lens, 7 elements, 7 to 21 mm, f/2.8

- lens: US5157550A/embodiment-14
- source: US5157550A
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 7 to 21
- f_number: 2.8
- half_field_deg: 30.7 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 7
elements with 1 aspheric surface. The focal length is 7 to 21 mm at f/2.8, with a half field of 30.7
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
| 1 | 7 | 2.8 | 30.7 | 35.671 | 0.8 | 1 | 14.98769 |
| 2 | 12 | 2.8 | not given | 14.997 | 10.511 | 11.963 | 14.98771 |
| 3 | 21 | 2.8 | 10.8 | 8.933 | 1 | 27.539 | 14.98735 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.2313 | 6 | 1.72825 / 28.46 | asphere |
| 2 | -32.177 | 1.354 | 1.72916 / 54.68 |  |
| 3 | 12.699 | d3 | air |  |
| 4 | 26.1911 | 4 | 1.72916 / 54.68 |  |
| 5 | -22.6847 | 1 | gradient 1 |  |
| 6 | 56.6806 | d6 | air |  |
| 7 | 30.6945 | 3 | 1.6779 / 55.33 |  |
| 8 | -55.1529 | d8 | air |  |
| 9 | infinity | 1.5 | air | stop |
| 10 | -4.7694 | 0.8166 | 1.7847 / 26.22 |  |
| 11 | -6.5193 | 0.7144 | air |  |
| 12 | -36.6465 | 1.5 | 1.7859 / 44.18 |  |
| 13 | -8.6012 | d13 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.6357E-06 | 1.7235E-08 | -5.4672E-11 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.80518 |
| 1 | 0.5875618 | N01 | -6.292E-02 |
| 1 | 0.5875618 | N02 | -1.1847E-02 |
| 1 | 0.5875618 | N03 | -2.6885E-03 |
| 1 | 0.6562725 | N00 | 1.7961 |
| 1 | 0.6562725 | N01 | -6.292E-02 |
| 1 | 0.6562725 | N02 | -1.0311E-02 |
| 1 | 0.6562725 | N03 | -2.5023E-03 |
| 1 | 0.4861327 | N00 | 1.82776 |
| 1 | 0.4861327 | N01 | -6.292E-02 |
| 1 | 0.4861327 | N02 | -1.5665E-02 |
| 1 | 0.4861327 | N03 | -3.1517E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7 | mm | 0.028 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 21 | mm | 0.084 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the index of the gradient glass as N0 + N1 x + N2 x² + N3 x³ from the front
  vertex on (standard point x_0 = 0).
- The patent does not print the image distance or the free diameters.
- The table was read by an AI from the text of the patent and traced before it was taken.
