# Vari-focal lens, 9 elements, 6 to 24 mm, f/2.8

- lens: US5157550A/embodiment-17
- source: US5157550A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass, gradient index
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 24
- f_number: 2.8
- half_field_deg: 34.4 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A vari-focal lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 9
elements with 2 aspheric surfaces. The focal length is 6 to 24 mm at f/2.8, with a half field of
34.4 to 9.1 degrees. The table gives 3 positions. The index of one lens changes along the axis.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.8 | 34.4 | 33.081 | 1 | 1 | 13.27852 |
| 2 | 12 | 2.8 | not given | 12.269 | 3 | 7.337 | 13.27877 |
| 3 | 24 | 2.8 | 9.1 | 1.768 | 1 | 20.139 | 13.27815 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 1.2 | 1.6779 / 50.72 |  |
| 2 | 14.4634 | 2.6 | air | asphere |
| 3 | 30.7415 | 5.6 | 1.80518 / 25.43 |  |
| 4 | -26.8672 | 1 | 1.7725 / 49.65 | part in front of the standard point |
| 5 | infinity | 0.2 | gradient 1 | standard point, not a real surface |
| 6 | 22.1495 | d6 | air |  |
| 7 | 25.0456 | 4.8 | 1.72916 / 54.68 |  |
| 8 | -12.1347 | 1 | 1.80518 / 25.43 |  |
| 9 | -99.6964 | d9 | air |  |
| 10 | 25.5501 | 4.5 | 1.72916 / 54.68 |  |
| 11 | -513.8671 | 2 | 1.80518 / 25.43 |  |
| 12 | -94.1939 | d12 | air |  |
| 13 | infinity | 2 | air | stop |
| 14 | -4.7723 | 1 | 1.72342 / 37.95 |  |
| 15 | 27.717 | 1.8079 | 1.72916 / 54.68 |  |
| 16 | -4.9528 | d16 | air | asphere |

Materials are index / Abbe number, or a gradient glass of the table below. Its index is the sum of N0j z^j,
with z from the vertex of the surface where it begins.


| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | 0 | -3.0782E-05 | -1.042E-07 |
| 16 | 0 | 4.1922E-04 | 3.3437E-05 |

| gradient | wavelength (um) | term | value |
|---|---|---|---|
| 1 | 0.5875618 | N00 | 1.7725 |
| 1 | 0.5875618 | N01 | -1.1294E-03 |
| 1 | 0.5875618 | N02 | -1.366E-02 |
| 1 | 0.6562725 | N00 | 1.7678 |
| 1 | 0.6562725 | N01 | -1.1294E-03 |
| 1 | 0.6562725 | N02 | -1.3577E-02 |
| 1 | 0.4861327 | N00 | 1.78336 |
| 1 | 0.4861327 | N01 | -1.1294E-03 |
| 1 | 0.4861327 | N02 | -1.3852E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | table |
| f_2 | focal length | position 2 | 12 | mm | 0.048 | printed | table |
| f_3 | focal length | position 3 | 24 | mm | 0.096 | printed | table |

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
