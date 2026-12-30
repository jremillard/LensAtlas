# Zoom lens, 10 elements, 4.739 to 21.575 mm

- lens: US7151638B2/embodiment-3
- source: US7151638B2
- example: Tables 5, 5A and 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.739 to 21.575
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming lens system and device using the zooming
lens system". It has 10 elements and 5 aspheric surfaces. The focal length is 4.739 to 21.575 mm.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d11 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.739 | 0.6 | 6.591 | 3.223 | 2 | 3.805 | 0.8001483 |
| 2 | 10.145 | 7.011 | 2.964 | 2.372 | 7.226 | 3.057 | 0.8000226 |
| 3 | 21.575 | 14.6 | 1.2 | 1 | 10.607 | 2.812 | 0.799712 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.92 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 27.776 | 2.67 | 1.7725 / 49.62 | element 2 |
| 3 | -397.862 | 0.1 | air |  |
| 4 | 19.683 | 1.79 | 1.7725 / 49.62 | element 3 |
| 5 | 37.587 | d5 | air |  |
| 6 | 19.021 | 0.79 | 1.835 / 42.98 | element 4, asphere |
| 7 | 3.765 | 2.11 | air |  |
| 8 | infinity | 1.66 | 1.84666 / 23.78 | element 5 |
| 9 | -7.904 | 0.64 | 1.8042 / 46.5 | element 6 |
| 10 | -76.544 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.674 | 3.65 | 1.58913 / 61.25 | element 7, asphere |
| 13 | -8.132 | 0.1 | air | asphere |
| 14 | 14.331 | 2.43 | 1.755 / 52.3 | element 8 |
| 15 | -6.459 | 0.8 | 1.69895 / 30.05 | element 9 |
| 16 | 5.298 | d16 | air |  |
| 17 | 12.5 | 1.84 | 1.5434 / 56 | element 10, asphere |
| 18 | -40.435 | d18 | air |  |
| 19 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -1.22579E-04 | -2.98179E-07 | -1.93092E-08 | -3.32554E-10 |
| 10 | 0 | -8.28512E-04 | -1.82812E-05 | 8.50623E-08 | -1.90374E-07 |
| 12 | 0 | -8.08852E-04 | 1.58812E-05 | -1.00403E-06 | 2.75151E-08 |
| 13 | 0 | 4.07275E-04 | -7.86358E-06 | 1.60507E-06 | -9.33131E-08 |
| 17 | 0 | -1.29441E-05 | 5.93123E-06 | -3.01006E-07 | 7.0645E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.739 | mm | 0.019 | printed | Tables 5, 5A and 6 in text.md |
| f_2 | focal length | position 2 | 10.145 | mm | 0.0406 | printed | Tables 5, 5A and 6 in text.md |
| f_3 | focal length | position 3 | 21.575 | mm | 0.0863 | printed | Tables 5, 5A and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the glass of the lens before it beside the air spaces behind surfaces 7 and 13
  and no glass beside surfaces 8 and 14 (lenses 5 and 8). The indices 1.84666 and 1.755 are
  calculated from the three printed focal lengths and the fixed place of the image; both are glasses
  that exist (Abbe numbers 23.78, printed for lens 1, and 52.3, from glass catalogs).
- The longest focal length is printed 21.575, the number of table 3; the table gives 21.665. The
  other two focal lengths fit exactly and the image stays in place at all three positions, so the
  table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
