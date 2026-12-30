# Projection zoom lens, 12 elements, 24.16 to 25.76 mm

- lens: US6084719A/example-6
- source: US6084719A
- example: Numerical Example 6 in text.md
- type: projection zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 24.16 to 25.76
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Projection lens". It has 12
elements and 1 aspheric surface. The focal length is 24.16 to 25.76 mm. The table gives 2 positions.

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
| 1 | 24.16 | 638.994 | 31.57 | 1.75 | 4.176241 |
| 2 | 25.76 | 638.994 | 27.56 | 5.76 | 4.176197 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.178 | 4.5 | 1.49377 / 57.1 | element 1 |
| 2 | 32.5 | 10.92 | air | asphere |
| 3 | 58 | 3.25 | 1.60549 / 60.6 | element 2 |
| 4 | 26.329 | d4 | air |  |
| 5 | 32.35 | 2.5 | 1.51825 / 64.1 | element 3 |
| 6 | 22.634 | 13.72 | air |  |
| 7 | 58.34 | 12.24 | 1.81078 / 40.9 | element 4 |
| 8 | -26 | 2.5 | 1.59911 / 39.2 | element 5 |
| 9 | -590.775 | 2.76 | air |  |
| 10 | infinity | 18.11 | air | stop |
| 11 | -35 | 2.6 | 1.81265 / 25.4 | element 6 |
| 12 | 90.124 | 10.62 | 1.62509 / 53.2 | element 7 |
| 13 | -41.13 | 0.2 | air |  |
| 14 | -700.784 | 6.41 | 1.66153 / 50.9 | element 8 |
| 15 | -64.763 | d15 | air |  |
| 16 | 129.863 | 7.25 | 1.62555 / 58.2 | element 9 |
| 17 | -106.445 | 6.09 | air |  |
| 18 | -38.847 | 3 | 1.81265 / 25.4 | element 10 |
| 19 | -68.242 | 0.2 | air |  |
| 20 | 74.936 | 11.04 | 1.60549 / 60.6 | element 11 |
| 21 | -128.91 | 20 | air |  |
| 22 | infinity | 5.6 | 1.492 / 58.6 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.268592 | -1.02493E-07 | -4.49139E-09 | 3.55066E-12 | -2.30194E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.16 | mm | 0.0966 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 25.76 | mm | 0.103 | printed | Numerical Example 6 in text.md |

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
