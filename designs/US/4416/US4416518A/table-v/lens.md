# Zoom lens, 6 elements, 7 mm, f/1.8

- lens: US4416518A/table-v
- source: US4416518A
- example: TABLE V and TABLE VI in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7
- f_number: 1.8
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Philips with aspheric surfaces on the moving elements, so that each moving group is a
single lens. It is one position of an eightfold zoom for small film formats and television tubes.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.852 | 6.3 | 1.677623 / 32.08 | element 1 |
| 2 | 17.997 | 31.4 | air | asphere |
| 3 | 31.08 | 10.395 | 1.622857 / 60.11 | element 2, asphere |
| 4 | 403.858 | 1.1 | air |  |
| 5 | 50.717 | 9.458 | 1.622857 / 60.11 | element 3, asphere |
| 6 | -279.735 | 1.75 | air |  |
| 7 | -33.369 | 0.866 | 1.622857 / 60.11 | element 4 |
| 8 | 21.567 | 52.4 | air | asphere |
| 9 | 18.083 | 5.662 | 1.622857 / 60.11 | element 5, asphere |
| 10 | -10.914 | 0.396 | 1.812529 / 25.3 | element 6 |
| 11 | -21.976 | 22.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.696979 | -5.38859E-06 | -9.03598E-09 | 3.92014E-12 | 0 |
| 3 | -1.13548 | -9.8821E-07 | -1.03273E-09 | 1.46391E-12 | 0 |
| 5 | -0.975088 | 1.30489E-06 | -3.89438E-10 | -6.31723E-13 | 0 |
| 8 | -0.152017 | -1.14601E-05 | 9.99829E-08 | -8.14572E-10 | 0 |
| 9 | -0.710788 | -1.99591E-05 | 2.71237E-08 | 1.99891E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7 | mm | 0.028 | printed | TABLE V and TABLE VI in text.md |
| bf | paraxial focus from the last surface |  | 22.19 | mm | 0.042 | printed | TABLE V and TABLE VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not name the wavelength of the indices. They are those of the e line: 1.622857
  with the Abbe number 60.11 is the glass SK16, which has 1.62286 and 60.1 there, and 1.62041 at the
  d line.
- Aperture: F/1.8 is printed in the claims, with this table.
- The patent gives a zoom range of 7 to 56 mm; the spaces of the other positions are only a drawing.
- C is the curvature at the vertex, lambda the conic constant K, and epsilon 2 to 5 are the terms of
  the powers 4, 6, 8 and 10. The formula itself is an image in the text; with this reading the focal
  length, the image distance and the sharpness come out right.
- The table was read by an AI from the text of the patent and traced before it was taken.
