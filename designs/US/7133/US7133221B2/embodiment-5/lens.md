# Camera lens, 9 elements, 50.9986 mm, f/2.54

- lens: US7133221B2/embodiment-5
- source: US7133221B2
- example: Numerical embodiment 5, table 5 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 50.9986 to 51.99
- f_number: 2.54
- half_field_deg: 23.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 9
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 50.9986 to 51.99 mm at f/2.54, with a half field of 23.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | d14 | d18 |
|---|---|---|---|---|
| 1 | 50.9986 | infinity | 0.1 | 41.6642 |
| 2 | 51.99 | 127.228 | 27.33 | 41.6642 |
| 3 | 51.25 | 427.737 | 7 | 41.6642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.795 | 2.46 | 1.83481 / 42.7 | element 1 |
| 2 | -729.779 | 0.1 | air |  |
| 3 | 25.603 | 2.48 | 1.834 / 37.2 | element 2 |
| 4 | 42.873 | 0.54 | air |  |
| 5 | 91.192 | 1.6 | 1.58144 / 40.8 | element 3 |
| 6 | 19.075 | 4.01 | air |  |
| 7 | infinity | 5.35 | air | stop |
| 8 | -32.043 | 4.02 | 1.84666 / 23.8 | diffractive, element 4 |
| 9 | -28.091 | 1.83 | air |  |
| 10 | -16.673 | 1.99 | 1.76182 / 26.5 | element 5 |
| 11 | -229.644 | 5.21 | 1.83481 / 42.7 | element 6 |
| 12 | -25.272 | 0.1 | air |  |
| 13 | -88.671 | 4.04 | 1.7725 / 49.6 | element 7 |
| 14 | -32.149 | d14 | air |  |
| 15 | 62.857 | 1.6 | 1.66672 / 48.3 | element 8 |
| 16 | 41.955 | 1.78 | air |  |
| 17 | 102.154 | 2.81 | 1.58144 / 40.8 | element 9 |
| 18 | -3539.971 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 8 | -0.00053662 | 1.8219E-06 | -1.169E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 50.9986 | mm | 0.204 | printed | Numerical embodiment 5, table 5 in text.md |
| f_2 | focal length | position 2 | 51.99 | mm | 0.208 | printed | Numerical embodiment 5, table 5 in text.md |
| f_3 | focal length | position 3 | 51.25 | mm | 0.205 | printed | Numerical embodiment 5, table 5 in text.md |
| magnification_2 | magnification | position 2 | -0.5 |  | 0.003 | printed | Numerical embodiment 5, table 5 in text.md; text on figure 13B |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the spaces of three positions but no object distances. The object distances of
  positions 2 and 3 are calculated so that the image stays in the same plane; the magnifications
  then are -0.500 and -0.127, and the text gives 0.5 for the closest object.
- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- The table writes "diffraction surface" beside surface 7 (flat, radius 0.000) and "aperture" beside
  surface 8. They must be exchanged: with the diffractive surface on surface 8 all three focal
  lengths fit, and the flat surface is the aperture in all the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
