# Projection television lens with a thin correction lens, 6 lenses, f = 135.71 mm

- lens: US4900139A/table-10
- source: US4900139A
- example: Table X, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.1
- half_field_deg: 23.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

| position | focal length | d2 | d13 |
|---|---|---|---|
| 1 | 135.71 | 48.71 | 11.73 |
| 2 | 134.97 | 44.8 | 5.42 |
| 3 | 134.36 | 41.5 | 1.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 184.313 | 17.3 | 1.491 / 57.2 | asphere |
| 2 | -4893.612 | d2 | air | asphere |
| 3 | -255.343 | 5.89 | 1.689 / 31.16 |  |
| 4 | 123.551 | 1.03 | air |  |
| 5 | 131.041 | 28.64 | 1.589 / 61.25 |  |
| 6 | -177.989 | 0.2 | air |  |
| 7 | 109.648 | 30.28 | 1.517 / 64.2 |  |
| 8 | -205.352 | 6.26 | air |  |
| 9 | 78.134 | 10 | 1.491 / 57.2 | asphere |
| 10 | 67.389 | 60.21 | air | asphere |
| 11 | -48.859 | 4 | 1.491 / 57.2 | asphere |
| 12 | -252.989 | 1.302 | air | asphere |
| 13 | infinity | d13 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.911E-07 | -7.792E-11 | 7.366E-15 | -4.384E-18 | 7.916E-22 | -3.5E-26 |
| 2 | 0 | -1.945E-07 | -5.934E-11 | 7.111E-15 | -3.414E-18 | 7.097E-22 | -4.415E-26 |
| 9 | 0 | -3.015E-08 | 8.356E-11 | -1.079E-13 | 4.778E-17 | -1.167E-20 | -8.726E-26 |
| 10 | 0 | 2.618E-08 | -3.268E-11 | 9.906E-14 | -1.459E-16 | 7.475E-20 | -1.894E-23 |
| 11 | 0 | 1.161E-06 | -6.628E-10 | 4.292E-13 | 9.961E-18 | -5.969E-20 | 1.511E-23 |
| 12 | 0 | 7.359E-07 | -5.86E-10 | 2.597E-13 | -4.923E-17 | 1.168E-24 | 6.336E-25 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 135.71 | mm | 0.543 | printed | Table X in text.md |
| f_2 | focal length, position 2 | 2 | 134.97 | mm | 0.54 | printed | Table X in text.md |
| f_3 | focal length, position 3 | 3 | 134.36 | mm | 0.537 | printed | Table X in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance d13 is the space between the last flat surface and the tube. The calculated distance
  changes just like the printed one, in all three positions.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 135.8 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
