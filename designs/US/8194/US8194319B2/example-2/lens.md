# Telephoto lens, 14 elements, 294 mm, f/4.31, diffractive

- lens: US8194319B2/example-2
- source: US8194319B2
- example: Second Numerical Example, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.31
- half_field_deg: 4.21
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon from the patent "Optical system and optical apparatus including the same".
A layer of resin filled with tiny particles of titanium oxide (index 1.70877, Abbe number 21.6) and
a diffractive face together correct the color errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.9128 | 7.89 | 1.48749 / 70.26 | element 1 |
| 2 | -298.4405 | 0.15 | air |  |
| 3 | 103.6309 | 6.96 | 1.48749 / 70.26 | element 2 |
| 4 | 1709.175 | 0.45 | 1.70877 / 21.63 | resin layer |
| 5 | infinity | 0.93 | air |  |
| 6 | -704.3912 | 3.4 | 1.84666 / 23.94 | element 4 |
| 7 | 312.1464 | 0.15 | air |  |
| 8 | 83.9618 | 4.28 | 1.62588 / 35.71 | element 5 |
| 9 | 132.9057 | 24.62 | air | diffractive |
| 10 | 46.5416 | 3 | 1.84666 / 23.94 | element 6 |
| 11 | 39.0555 | 11.76 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | 271.0573 | 3.11 | 1.76182 / 26.53 | element 7 |
| 14 | -116.058 | 2 | 1.83481 / 42.72 | element 8 |
| 15 | 81.7076 | 32.34 | air |  |
| 16 | 430.5218 | 1.6 | 1.84666 / 23.94 | element 9 |
| 17 | 41.7218 | 5.13 | 1.62588 / 35.71 | element 10 |
| 18 | -93.3203 | 1 | air |  |
| 19 | 78.106 | 5.84 | 1.66998 / 39.29 | element 11 |
| 20 | -44.7552 | 1.6 | 1.60738 / 56.83 | element 12 |
| 21 | 34.7411 | 5.79 | air |  |
| 22 | -53.7728 | 1.7 | 1.48749 / 70.26 | element 13 |
| 23 | 178.4754 | 4.17 | air |  |
| 24 | 65.9606 | 8.23 | 1.62004 / 36.28 | element 14 |
| 25 | -47.1859 | 2.5 | 1.84666 / 23.94 | element 15 |
| 26 | -89.6667 | 83.97 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 9 | -4.62885E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | lens table of Second Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 83.97 | mm | 0.1 | printed | lens table of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase term C1 of the patent is C2 here. It counts as an added optical path in mm.
- The space behind the stop, surface 12, is printed as 0.00. With it the focal length is 313.0 mm
  and the lens is not sharp. With 4.00, the value of the first example, the printed 294.0 mm and
  83.97 mm follow and the lens is sharp. So 4.00 is used.
- In the row of the stop the patent prints 36.8250 in the column of the radii. That is probably its
  diameter; the stop is flat here.
- The radius of surface 5 is printed as -9.9823E+13 and is flat here.
- The table was read by an AI from the text of the patent and traced before it was taken.
