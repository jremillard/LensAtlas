# Zoom lens for a copying machine, 5 elements, 210.1 to 185.5 mm, f/7.1 to 6.4

- lens: US5600489A/embodiment-6
- source: US5600489A
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 210.1 to 185.5
- f_number: 7.1 to 6.4
- half_field_deg: not given
- magnification: -1 to -2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for a copying machine by Minolta. It makes copies from half size to double size while
the original and the copy stay where they are: the front and the rear element move against the
middle group, and the whole lens moves along. It has 5 elements and 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d2 | d9 | d11 |
|---|---|---|---|---|---|---|---|---|
| 1 | 210.1 | 7.1 | not given | 407.8659 | -1 | 1.878 | 1.461 | 400.3621 |
| 2 | 185.5 | 6.4 | not given | 517.7102 | -0.5 | 26.079 | 15.255 | 252.4003 |
| 3 | 185.5 | 6.4 | not given | 260.2632 | -2 | 13.99 | 32 | 505.2715 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -126 | 3.8 | 1.5168 / 64.2 | element 1, asphere |
| 2 | -326.97 | d2 | air |  |
| 3 | 44.55 | 8.3 | 1.6968 / 56.5 | element 2, asphere |
| 4 | 94.8 | 6.3 | air |  |
| 5 | -299.62 | 3.7 | 1.5927 / 35.5 | element 3 |
| 6 | 43.04 | 5 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 81.18 | 4.9 | 1.7725 / 49.8 | element 4 |
| 9 | -135.02 | d9 | air |  |
| 10 | 179.97 | 3.6 | 1.5168 / 64.2 | element 5 |
| 11 | 105.37 | d11 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.071E-07 | -5.104E-11 | 1.937E-14 | 1.149E-17 |
| 3 | 0 | -1.704E-07 | -1.056E-10 | -4.616E-16 | -3.649E-17 |
| 11 | 0 | 2.023E-08 | -1.063E-10 | 5.614E-14 | 1.09E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 210.1 | mm | 0.44121 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 185.5 | mm | 0.38955 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 185.5 | mm | 0.38955 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -32.97 for the radius of surface 2. A digit is lost: with -32.97 the focal
  length is 54 mm. With -326.97 the printed focal lengths come out, and the distance from original
  to copy stays the same at all three magnifications, as in the other examples (within 0.13 mm).
  -325.97 and -327.97 would do nearly as well; the difference is 0.1 percent of the focal length.
- The three positions are for magnifications of -1, -0.5 (reduction) and -2 (enlargement). The
  patent prints them but no object distance. The object distance and the last thickness are
  calculated from them. The distance from original to copy is then 847.67, 847.54 and 847.62 mm, and
  the patent says that it stays constant. This proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
