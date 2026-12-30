# Folded telephoto lens for a phone, 5 elements, 14 mm, f/2.8

- lens: US9557627B2/table-1
- source: US9557627B2
- example: Table 1, in text.md
- type: phone camera lens
- elements: 5
- surfaces: sphere, even asphere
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
elements with 8 aspheric surfaces. The focal length is 14 mm at f/2.8, with a half field of 13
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
| 1 | 14 | 2.8 | 13 | infinity | 0.4677 |
| 2 | not given | 2.8 | 13 | 1000 | 0.6632 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4 | air |  |
| 2 | infinity | 0.7 | air |  |
| 3 | infinity | -0.65 | air | stop |
| 4 | 4.919 | 0.9794 | 1.603 / 65.5 |  |
| 5 | 283.626 | 0.02 | air |  |
| 6 | infinity | 2.7 | 1.755 / 27.5 | plane plate |
| 7 | infinity | 2.7 | 1.755 / 27.5 | plane plate |
| 8 | infinity | 0.8 | air |  |
| 9 | -3.738 | 1.1615 | 1.544 / 56.1 | asphere |
| 10 | -5.923 | 0.1032 | air | asphere |
| 11 | -56.277 | 0.6277 | 1.632 / 23.3 | asphere |
| 12 | 4.926 | 0.707 | air | asphere |
| 13 | 8.441 | 0.7873 | 1.544 / 56.1 | asphere |
| 14 | 125.744 | 1.6835 | air | asphere |
| 15 | 6.125 | 1.4306 | 1.632 / 23.1 | asphere |
| 16 | 7.777 | 1.2315 | air | asphere |
| 17 | infinity | 0.3 | 1.516 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -4.95235E-04 | 1.26188E-03 | -6.9103E-05 |
| 10 | 0 | -6.74443E-04 | 2.09695E-04 | 1.34439E-05 |
| 11 | 0 | -4.08217E-03 | -1.5592E-03 | 2.68747E-05 |
| 12 | 0 | -5.01441E-03 | -6.37899E-04 | 3.48487E-05 |
| 13 | 0 | -1.03487E-02 | -7.2654E-05 | -5.34079E-05 |
| 14 | 0 | -9.09323E-03 | -1.55078E-04 | -3.02572E-05 |
| 15 | 0 | -3.06668E-03 | 9.82521E-05 | 0 |
| 16 | 0 | -3.50948E-03 | 7.05343E-05 | 0 |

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
