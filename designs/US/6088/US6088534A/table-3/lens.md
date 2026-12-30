# Zoom lens, 4 elements, 36.2 to 77.5 mm, f/4.5

- lens: US6088534A/table-3
- source: US6088534A
- example: Tables 3 and 4 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 77.5
- f_number: 4.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Camera having an aperture controllable shutter".
It has 4 elements and 4 aspheric surfaces. The focal length is 36.2 to 77.5 mm at f/4.5. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 36.2 | 4.5 | 13.968 | 10.00711 |
| 2 | 53 | not given | 7.95 | 27.56421 |
| 3 | 77.5 | not given | 3.85 | 53.16843 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.708 | 2.3 | 1.5834 / 30.23 | element 1, asphere |
| 2 | 12.092 | 3.819 | air | asphere |
| 3 | 34.481 | 4.2 | 1.493 / 58.34 | element 2 |
| 4 | -10.838 | d4 | air | asphere |
| 5 | -29.336 | 3.68 | 1.493 / 58.34 | element 3, asphere |
| 6 | -20.652 | 4.768 | air |  |
| 7 | -10.486 | 1 | 1.72 / 50.31 | element 4 |
| 8 | -31.8 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.04549 | -3.6511E-04 | -5.5737E-06 | 1.0614E-07 | 1.3568E-09 | -1.2031E-09 | -4.8998E-11 | -4.4352E-12 | -4.0059E-13 | -3.7045E-14 |
| 2 | 0.297 | -2.9932E-04 | -4.1555E-06 | 8.3528E-07 | 1.0008E-07 | 7.4052E-09 | 5.0208E-11 | 1.5672E-12 | -5.6148E-14 | -1.7952E-14 |
| 4 | 0.2069 | 3.4345E-05 | -3.6562E-07 | 1.534E-07 | 2.5656E-08 | 2.3567E-09 | 6.2535E-11 | 3.7394E-12 | 1.6968E-13 | 1.744E-15 |
| 5 | -0.02813 | 8.1203E-05 | -4.5223E-06 | 6.4148E-07 | 4.4672E-08 | -1.8322E-09 | -2.3925E-11 | 3.8308E-13 | 4.1811E-13 | 7.904E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Tables 3 and 4 in text.md |
| f_2 | focal length | position 2 | 53 | mm | 0.212 | printed | Tables 3 and 4 in text.md |
| f_3 | focal length | position 3 | 77.5 | mm | 0.31 | printed | Tables 3 and 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed F-number, 4.5, is that of the shortest focal length. The patent keeps the diameter of
  the opening the same while zooming, so the F-number grows with the focal length.
- The conic parameter of the patent is K + 1.
- Table 3 prints r5 = 29.336 without a minus sign. With it the focal lengths are 19.6, 19.2 and 19.0
  mm. With -29.336 they are 36.2, 52.9 and 77.4 mm, as printed (36.2, 53.0, 77.5).
- The table was read by an AI from the text of the patent and traced before it was taken.
