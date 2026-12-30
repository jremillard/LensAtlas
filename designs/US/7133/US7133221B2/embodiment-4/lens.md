# Camera lens, 10 elements, 99.27126 mm, f/2.89

- lens: US7133221B2/embodiment-4
- source: US7133221B2
- example: Numerical embodiment 4, table 4 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 70.64 to 99.2713
- f_number: 2.89
- half_field_deg: 12.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 10
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 70.64 to 99.2713 mm at f/2.89, with a half field of 12.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d14 | d20 |
|---|---|---|---|---|
| 1 | 99.27126 | infinity | 1.34 | 42.4108 |
| 2 | 82.54 | 259.117 | 34.44 | 42.4108 |
| 3 | 70.64 | 159.852 | 67.54 | 42.4108 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.7 | 4.2 | 1.713 / 53.9 | element 1 |
| 2 | 167.876 | 0.1 | air |  |
| 3 | 60.406 | 4.2 | 1.83481 / 42.7 | element 2 |
| 4 | 90.573 | 9.63 | air |  |
| 5 | 85.823 | 6.31 | 1.834 / 37.2 | element 3 |
| 6 | -4510.219 | 0.74 | air |  |
| 7 | -121.466 | 1.8 | 1.78472 / 25.7 | element 4 |
| 8 | 54.598 | 3.56 | air | diffractive |
| 9 | infinity | 3.54 | air | stop |
| 10 | -56.2 | 1.8 | 1.60342 / 38 | element 5 |
| 11 | -581.487 | 4.5 | 1.83481 / 42.7 | element 6 |
| 12 | -60.821 | 1.8 | air |  |
| 13 | 348.604 | 4 | 1.834 / 37.2 | element 7 |
| 14 | -114.818 | d14 | air |  |
| 15 | 50.78 | 4 | 1.83481 / 42.7 | element 8 |
| 16 | -239.199 | 0.1 | air |  |
| 17 | -248.58 | 3 | 1.7725 / 49.6 | element 9 |
| 18 | 30.282 | 14.72 | air |  |
| 19 | 31.589 | 4 | 1.48749 / 70.2 | element 10 |
| 20 | 35.273 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -0.00026408 | 3.9171E-07 | -5.6015E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 99.27126 | mm | 0.397 | printed | Numerical embodiment 4, table 4 in text.md |
| f_2 | focal length | position 2 | 82.54 | mm | 0.33 | printed | Numerical embodiment 4, table 4 in text.md |
| f_3 | focal length | position 3 | 70.64 | mm | 0.283 | printed | Numerical embodiment 4, table 4 in text.md |
| magnification_3 | magnification | position 3 | -1 |  | 0.01 | printed | Numerical embodiment 4, table 4 in text.md; text (paragraph on the figures and expression 1) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces of three positions but no object distances. The object distances of
  positions 2 and 3 are calculated so that the image stays in the same plane; the magnifications
  then are -0.500 and -1.000, and the text gives 1 for the closest object.
- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- The table was read by an AI from the text of the patent and traced before it was taken.
