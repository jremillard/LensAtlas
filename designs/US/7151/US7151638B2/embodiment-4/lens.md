# Zoom lens, 10 elements, 4.741 to 21.624 mm, f/3.42 to 4.99

- lens: US7151638B2/embodiment-4
- source: US7151638B2
- example: Tables 7, 7A and 8 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.741 to 21.624
- f_number: 3.42 to 4.99
- half_field_deg: 39.12 to 9.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zooming lens system and device using the zooming
lens system". It has 10 elements and 5 aspheric surfaces. The focal length is 4.741 to 21.624 mm at
f/3.42 to 4.99, with a half field of 39.12 to 9.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d11 | d16 | d18 | d20 | F-number | half field (deg) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.741 | 0.6 | 6.288 | 3.888 | 2 | 3.44 | 0.7998599 | 3.42 | 39.12 |
| 2 | 10.112 | 6.16 | 2.111 | 3.173 | 7.785 | 2.547 | 0.7996195 | not given | not given |
| 3 | 21.624 | 15.04 | 1.2 | 1 | 11.065 | 2.351 | 0.7999339 | 4.99 | 9.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.656 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 29.314 | 2.72 | 1.7725 / 49.62 | element 2 |
| 3 | -219.341 | 0.1 | air |  |
| 4 | 20.153 | 1.8 | 1.7725 / 49.62 | element 3 |
| 5 | 33.538 | d5 | air |  |
| 6 | 18.011 | 0.84 | 1.835 / 42.98 | element 4, asphere |
| 7 | 3.936 | 2.07 | air |  |
| 8 | 74.837 | 1.95 | 1.84666 / 23.78 | element 5 |
| 9 | -9.146 | 0.74 | 1.8042 / 46.5 | element 6 |
| 10 | 759.807 | d10 | air | asphere |
| 11 | infinity | d11 | air | stop |
| 12 | 8.333 | 3.34 | 1.58913 / 61.25 | element 7, asphere |
| 13 | -8.827 | 0.1 | air | asphere |
| 14 | 12.236 | 2.45 | 1.755 / 52.3 | element 8 |
| 15 | -7.054 | 0.8 | 1.69895 / 30.05 | element 9 |
| 16 | 4.892 | d16 | air |  |
| 17 | 10.651 | 1.83 | 1.58913 / 61.25 | element 10, asphere |
| 18 | -261.223 | d18 | air |  |
| 19 | infinity | 0.9 | 1.5168 / 64.2 | plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | -8.08791E-05 | -2.03124E-06 | 6.26638E-09 | -6.12352E-11 |
| 10 | 0 | -7.52609E-04 | -1.24401E-05 | -9.65466E-07 | -8.33332E-08 |
| 12 | 0 | -7.07947E-04 | -1.16179E-06 | 6.72505E-08 | -2.53913E-08 |
| 13 | 0 | 3.43658E-04 | -1.44022E-06 | -1.33484E-07 | -1.40822E-08 |
| 17 | 0 | -4.7541E-05 | 1.15429E-05 | -4.87258E-07 | 9.54084E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.741 | mm | 0.019 | printed | Tables 7, 7A and 8 in text.md |
| f_2 | focal length | position 2 | 10.112 | mm | 0.0404 | printed | Tables 7, 7A and 8 in text.md |
| f_3 | focal length | position 3 | 21.624 | mm | 0.0865 | printed | Tables 7, 7A and 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The coefficient A6 of surface 10 is printed -124401 x 10^-5; the decimal point is missing.
- The table prints the glass of the lens before it beside the air spaces behind surfaces 7 and 13
  and no glass beside surfaces 8 and 14 (lenses 5 and 8). The indices 1.84666 and 1.755 are
  calculated from the three printed focal lengths and the fixed place of the image; both are glasses
  that exist (Abbe numbers 23.78, printed for lens 1, and 52.3, from glass catalogs).
- The table was read by an AI from the text of the patent and traced before it was taken.
