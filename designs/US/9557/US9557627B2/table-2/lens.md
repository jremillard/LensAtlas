# Folded telephoto lens for a phone, 5 elements, 14 mm, f/2.8

- lens: US9557627B2/table-2
- source: US9557627B2
- example: Table 2, in text.md
- type: phone camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded camera lens systems". It has 5
elements with 9 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
degrees. A prism bends the light by 90 degrees between the first lens and the others. The path is
drawn straight here.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d18 |
|---|---|---|---|---|---|
| 1 | 14 | 2.8 | 13 | infinity | 0.6343 |
| 2 | not given | 2.8 | 13 | 1000 | 0.8321 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | infinity | 0.6 | air |  |
| 3 | infinity | -0.55 | air | stop |
| 4 | 5.473 | 0.9043 | 1.535 / 55.7 | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 2.7 | 1.535 / 55.7 | plane plate |
| 7 | infinity | 2.7 | 1.535 / 55.7 | plane plate |
| 8 | infinity | 0.1 | air |  |
| 9 | 4.87 | 1.2 | 1.535 / 57.7 | asphere |
| 10 | -7.241 | 0.1 | air | asphere |
| 11 | -5.858 | 0.6 | 1.639 / 23.3 | asphere |
| 12 | 3.076 | 1.6867 | air | asphere |
| 13 | -12.779 | 0.6 | 1.535 / 57.7 | asphere |
| 14 | 4.681 | 0.1 | air | asphere |
| 15 | 4.37 | 2.5781 | 1.639 / 23.3 | asphere |
| 16 | -12.333 | 1.2623 | air | asphere |
| 17 | infinity | 0.3 | 1.516 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.28629376 | 0 | 0 | 0 | 0 |
| 9 | 0 | -4.06043E-04 | -4.42225E-04 | 4.79237E-05 | 0 |
| 10 | 0 | 7.1437E-03 | -2.31717E-03 | 2.06661E-04 | -8.00876E-06 |
| 11 | 0 | 1.20673E-02 | -2.79971E-03 | 1.31854E-04 | 0 |
| 12 | 0 | 6.22474E-03 | -6.10401E-04 | -4.58721E-05 | 0 |
| 13 | 0 | -6.26273E-03 | -2.72738E-04 | 0 | 0 |
| 14 | 0 | -1.38907E-02 | 7.31448E-05 | 0 | 0 |
| 15 | 0 | -9.59849E-03 | 1.51839E-04 | 0 | 0 |
| 16 | 0 | -2.96605E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.084 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints distances and radii behind the reflecting face with the axis turned round
  (negative distances). Here the path is unfolded: from surface 8 on, the signs of distances, radii
  and aspheric terms are changed.
- Surface 7 is the reflecting face of the prism, tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
