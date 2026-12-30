# Camera lens, 14 elements, 180.0042 mm, f/3.6

- lens: US7133221B2/embodiment-8
- source: US7133221B2
- example: Numerical embodiment 8, table 8 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180.0042
- f_number: 3.6
- half_field_deg: 6.85
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon from the patent "Lens system and optical device having the same". It has 14
elements with spherical surfaces and one diffractive surface that corrects the color errors. The
focal length is 180.0042 mm at f/3.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -250.911 | 3.55 | 1.51633 / 64.1 | element 1 |
| 2 | -111.51 | 0.15 | air |  |
| 3 | 101.658 | 8.97 | 1.48749 / 70.2 | element 2 |
| 4 | -93.826 | 1.89 | air |  |
| 5 | -86.687 | 2.7 | 1.834 / 37.2 | element 3 |
| 6 | -847.355 | 0.15 | air |  |
| 7 | 51.759 | 5.75 | 1.48749 / 70.2 | element 4 |
| 8 | 158.8 | 11.13 | air |  |
| 9 | 51.995 | 2.9 | 1.83481 / 42.7 | diffractive, element 5 |
| 10 | 37.408 | 2.49 | air |  |
| 11 | 73.131 | 3.95 | 1.48749 / 70.2 | element 6 |
| 12 | -247.516 | 2.36 | air |  |
| 13 | -2186.697 | 1.8 | 1.83481 / 42.7 | element 7 |
| 14 | 47.336 | 4.1 | air |  |
| 15 | -95.398 | 1.6 | 1.48749 / 70.2 | element 8 |
| 16 | 52.429 | 4.22 | 1.84666 / 23.8 | element 9 |
| 17 | 358.965 | 35.5 | air |  |
| 18 | infinity | 12.3 | air | stop |
| 19 | 38.007 | 5.16 | 1.71999 / 50.2 | element 10 |
| 20 | 3906.039 | 0.15 | air |  |
| 21 | 85.125 | 4.7 | 1.51633 / 64.1 | element 11 |
| 22 | -52.785 | 3.22 | 1.58144 / 40.8 | element 12 |
| 23 | 26.62 | 25.3 | air |  |
| 24 | -24.417 | 3 | 1.84666 / 23.8 | element 13 |
| 25 | -27.162 | 0.15 | air |  |
| 26 | 60.116 | 4.38 | 1.48749 / 70.2 | element 14 |
| 27 | 200.876 | 67.7515 | air | to the image |

Materials are index / Abbe number.

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 9 | -7.709E-05 | 2.9651E-08 | -2.137E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180.00418 | mm | 0.72 | printed | Numerical embodiment 8, table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the added phase as (2 pi / wavelength) (C_1 h^2 + C_2 h^4 + C_3 h^6). Here C2, C4
  and C6 are these C_1, C_2 and C_3.
- The radius of surface 1 is printed as -205.911 in this patent and as -250.911 in US6992839B2,
  which has the same table. -250.911 is used: with it all three focal lengths fit exactly, with the
  other they are 4 to 6 % off. The radius of surface 21 is printed as 85.125 here and as 85.129
  there; 85.125 fits the printed focal length 180.00418 better.
- The table is for an object at infinity. For near objects the patent prints other spaces without
  the object distance: focal length 154.85, d12 = 19.23, d17 = 18.63, d18 = 6.33, d23 = 31.28; focal
  length 116.55, d12 = 35.71, d17 = 2.15, d18 = 0.5, d23 = 37.11. These focal lengths follow from
  the table too, within 0.2 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
