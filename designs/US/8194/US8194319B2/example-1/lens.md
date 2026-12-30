# Telephoto lens, 14 elements, 294 mm, f/4.14, diffractive

- lens: US8194319B2/example-1
- source: US8194319B2
- example: First Numerical Example, in text.md
- type: camera lens
- elements: 15
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 294
- f_number: 4.14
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
| 1 | 131.4134 | 8.4 | 1.48749 / 70.26 | element 1 |
| 2 | -362.0158 | 0.15 | air |  |
| 3 | 105.63 | 7.24 | 1.48749 / 70.26 | element 2 |
| 4 | 1575.6344 | 0.51 | 1.70877 / 21.63 | resin layer, diffractive |
| 5 | -325820 | 6.03 | air |  |
| 6 | -569.9869 | 3.4 | 1.84666 / 23.94 | element 4 |
| 7 | 289.8452 | 2.85 | air |  |
| 8 | 72.6123 | 4.6 | 1.62588 / 35.71 | element 5 |
| 9 | 119.1875 | 16.97 | air |  |
| 10 | 45.6568 | 3 | 1.84666 / 23.94 | element 6 |
| 11 | 37.8116 | 12.1 | air |  |
| 12 | infinity | 4 | air | stop |
| 13 | 271.0125 | 3.12 | 1.76182 / 26.53 | element 7 |
| 14 | -124.7583 | 2 | 1.83481 / 42.72 | element 8 |
| 15 | 81.7076 | 28.91 | air |  |
| 16 | 385.3097 | 1.6 | 1.84666 / 23.94 | element 9 |
| 17 | 42.0054 | 5.18 | 1.62588 / 35.71 | element 10 |
| 18 | -93.7225 | 1 | air |  |
| 19 | 76.3603 | 5.92 | 1.66998 / 39.29 | element 11 |
| 20 | -45.9821 | 1.6 | 1.60738 / 56.83 | element 12 |
| 21 | 34.883 | 5.71 | air |  |
| 22 | -55.0447 | 1.7 | 1.48749 / 70.26 | element 13 |
| 23 | 173.5912 | 4.13 | air |  |
| 24 | 66.1778 | 7.99 | 1.62004 / 36.28 | element 14 |
| 25 | -51.8413 | 2.5 | 1.84666 / 23.94 | element 15 |
| 26 | -98.4185 | 85.94 | air | to the image |

Materials are index / Abbe number.

| surface | C2 |
|---|---|
| 4 | -3.95579E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 294 | mm | 1.18 | printed | lens table of First Numerical Example in text.md |
| bf | paraxial focus from the last surface of the table |  | 85.94 | mm | 0.1 | printed | lens table of the example in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase term C1 of the patent is C2 here. It counts as an added optical path in mm.
- The thickness of surface 19 is missing in the text. It is calculated: 5.92 mm gives the printed
  focal length of 294.0 mm and the printed back focus of 85.94 mm at the same time, and the lens is
  sharp with it.
- The radius of surface 5 is printed as -325820.
- The table was read by an AI from the text of the patent and traced before it was taken.
