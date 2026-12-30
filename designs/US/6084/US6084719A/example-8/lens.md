# Projection zoom lens, 12 elements, 24.22 to 25.83 mm

- lens: US6084719A/example-8
- source: US6084719A
- example: Numerical Example 8 in text.md
- type: projection zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.22 to 25.83
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 12
elements and 1 aspheric surface. The focal length is 24.22 to 25.83 mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d4 | d15 | d23 |
|---|---|---|---|---|---|
| 1 | 24.22 | 639.36 | 31.79 | 2.04 | 4.020478 |
| 2 | 25.83 | 639.357 | 27.77 | 6.06 | 4.022565 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.304 | 4.5 | 1.49375 / 57.4 | element 1 |
| 2 | 32.51 | 9.81 | air | asphere |
| 3 | 55.996 | 3.25 | 1.60548 / 60.6 | element 2 |
| 4 | 26.593 | d4 | air |  |
| 5 | 32.722 | 2.5 | 1.51825 / 64.1 | element 3 |
| 6 | 22.695 | 13.56 | air |  |
| 7 | 57.971 | 12.5 | 1.81078 / 40.9 | element 4 |
| 8 | -25.981 | 2.5 | 1.59911 / 39.2 | element 5 |
| 9 | -572.163 | 3.01 | air |  |
| 10 | infinity | 18.06 | air | stop |
| 11 | -34.963 | 2.6 | 1.81264 / 25.4 | element 6 |
| 12 | 88.244 | 10.65 | 1.62508 / 53.2 | element 7 |
| 13 | -40.99 | 0.2 | air |  |
| 14 | -798.156 | 6.35 | 1.66152 / 50.9 | element 8 |
| 15 | -66.036 | d15 | air |  |
| 16 | 135.725 | 7.2 | 1.62555 / 58.2 | element 9 |
| 17 | -104.201 | 6.05 | air |  |
| 18 | -38.759 | 3 | 1.81264 / 25.4 | element 10 |
| 19 | -66.512 | 0.2 | air |  |
| 20 | 74.791 | 11.25 | 1.60548 / 60.6 | element 11 |
| 21 | -132.007 | 20 | air |  |
| 22 | infinity | 5.6 | 1.49296 / 58.6 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.261267 | -1.08731E-07 | -4.87427E-09 | 3.92883E-12 | -2.45537E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.22 | mm | 0.0969 | printed | Numerical Example 8 in text.md |
| f_2 | focal length | position 2 | 25.83 | mm | 0.103 | printed | Numerical Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance follows from the printed distance of 820 mm between the screen and the
  original picture. The image then stays in place within 0.002 mm between the two positions.
- The table prints the glasses n4 = 1.81078 and n5 = 1.59911 one line too low, at surfaces 8 and 9.
  They belong to surfaces 7 and 8: the text describes a convex lens that is cemented to the next,
  concave lens, and only then both printed focal lengths follow.
- Real rays at the edge of the field show that K is the usual conic constant, as printed.
- The table gives no F-number and no field angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
