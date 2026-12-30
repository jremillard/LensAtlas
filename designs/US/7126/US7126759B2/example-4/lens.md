# Zoom lens, 16 elements, 17.55 to 53.4 mm, f/2.89

- lens: US7126759B2/example-4
- source: US7126759B2
- example: Example 4, table 4 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.55 to 53.4
- f_number: 2.89
- half_field_deg: 41.67 to 15.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 1
aspheric surface. The focal length is 17.55 to 53.4 mm at f/2.89, with a half field of 41.67 to
15.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d21 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 17.55 | 2.89 | 41.67 | 40.9588 | 1.35 | 17.4155 | 39.07577 |
| 2 | 30.79 | 2.89 | 25.62 | 15.5365 | 12.2553 | 13.0928 | 41.06452 |
| 3 | 53.4 | 2.89 | 15.49 | 1.75 | 23.9017 | 6.0581 | 51.25642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.9179 | 2 | 1.8061 / 40.94 | element 1 |
| 2 | 21.9529 | 14.9387 | air |  |
| 3 | 85.586 | 2 | 1.796681 / 45.37 | element 2 |
| 4 | 41.8649 | 6.6331 | air | asphere |
| 5 | -88.8627 | 1.3 | 1.56907 / 71.31 | element 3 |
| 6 | 79.4414 | 3.4131 | 1.84666 / 23.78 | element 4 |
| 7 | 4482.0238 | d7 | air |  |
| 8 | 265.624 | 4.1124 | 1.6968 / 55.52 | element 5 |
| 9 | -53.0226 | 1 | 1.80518 / 25.43 | element 6 |
| 10 | -85.4782 | 0.1 | air |  |
| 11 | 48.4579 | 1 | 1.84666 / 23.78 | element 7 |
| 12 | 28.3332 | 6 | 1.48749 / 70.24 | element 8 |
| 13 | 609.7882 | 4.738 | air |  |
| 14 | 44.003 | 5.8155 | 1.6968 / 55.52 | element 9 |
| 15 | -207.968 | d15 | air |  |
| 16 | infinity | 1.2 | air | stop |
| 17 | 132.9964 | 4.2981 | 1.84666 / 23.78 | element 10 |
| 18 | -24.6683 | 1 | 1.804 / 46.58 | element 11 |
| 19 | 52.5868 | 2.6051 | air |  |
| 20 | -31.0252 | 1 | 1.804 / 46.58 | element 12 |
| 21 | 108.4429 | d21 | air |  |
| 22 | 1202.2229 | 5 | 1.49782 / 82.52 | element 13 |
| 23 | -26.9875 | 0.1 | air |  |
| 24 | 152.4677 | 2.7 | 1.618 / 63.38 | element 14 |
| 25 | -129.6517 | 0.1 | air |  |
| 26 | 54.2036 | 6 | 1.49782 / 82.52 | element 15 |
| 27 | -30.0273 | 1 | 1.84666 / 23.78 | element 16 |
| 28 | -162.9006 | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | -1 | -4.0578E-06 | -3.1727E-09 | -1.9947E-11 | 5.7711E-14 | -9.4474E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.55 | mm | 0.0702 | printed | Example 4, table 4 in text.md |
| f_2 | focal length | position 2 | 30.79 | mm | 0.123 | printed | Example 4, table 4 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | Example 4, table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic numbers are printed for a formula in which a sphere has K = 1. The conic constant is one
  less.
- The space behind surface 13 is printed as 1.0047, which seems to be its value at the shortest
  distance: the lens group in front of it moves for focusing. For an object at infinity it must be
  4.738: this value is calculated from the printed focal lengths. With it all three focal lengths
  fit, and so do the magnifications of the lens groups that the patent prints. Examples 5, 6, 8 and
  11 print a value of this size.
- The table was read by an AI from the text of the patent and traced before it was taken.
