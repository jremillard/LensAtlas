# Camera lens, 6 elements, 34.73836 mm, f/2.9

- lens: US7133221B2/embodiment-1
- source: US7133221B2
- example: Numerical embodiment 1, table 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.73836
- f_number: 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 6
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 34.73836 mm at f/2.9.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.963 | 2.47 | 1.7725 / 49.6 | diffractive, element 1 |
| 2 | 76.991 | 0.1 | air |  |
| 3 | 12.335 | 3.4 | 1.7495 / 35.3 | element 2 |
| 4 | -346.452 | 1.8 | 1.76182 / 26.5 | element 3 |
| 5 | 9.016 | 3.72 | air |  |
| 6 | infinity | 4.82 | air | stop |
| 7 | -9.41 | 1 | 1.7495 / 35.3 | element 4 |
| 8 | 608.44 | 2.16 | 1.60342 / 38 | element 5 |
| 9 | -12.43 | 0.1 | air |  |
| 10 | -389.588 | 1.58 | 1.83481 / 42.7 | element 6 |
| 11 | -26.84 | 14.7533 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 1 | -0.00042979 | 2.332E-06 | -2.6528E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.73836 | mm | 0.139 | printed | Numerical embodiment 1, table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- C_3 is printed without a minus sign; the negative sign is used: C_3 is negative in the other seven
  examples, and with it light on the axis comes together twice as well.
- The table was read by an AI from the text of the patent and traced before it was taken.
