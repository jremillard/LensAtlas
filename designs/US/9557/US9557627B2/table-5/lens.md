# Folded telephoto lens for a phone, 5 elements, 14 mm, f/2.8

- lens: US9557627B2/table-5
- source: US9557627B2
- example: Table 5, in text.md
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
| 1 | 14 | 2.8 | 13 | infinity | 1.4854 |
| 2 | not given | 2.8 | 13 | 1000 | 1.681 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air |  |
| 2 | infinity | 0.6 | air |  |
| 3 | infinity | -0.55 | air | stop |
| 4 | 5.297 | 0.7 | 1.544 / 56.1 | asphere |
| 5 | infinity | 0 | air |  |
| 6 | infinity | 2.7 | 1.544 / 56.1 | plane plate |
| 7 | infinity | 2.7 | 1.544 / 56.1 | plane plate |
| 8 | infinity | 0 | air |  |
| 9 | infinity | 0.7 | 1.544 / 56.1 |  |
| 10 | -5.297 | 0.1 | air | asphere |
| 11 | -6.222 | 1.4722 | 1.632 / 23.3 | asphere |
| 12 | 9.165 | 2.3621 | air | asphere |
| 13 | 86.85 | 0.5582 | 1.544 / 56.1 | asphere |
| 14 | 3.76 | 0.1 | air | asphere |
| 15 | 4.205 | 2.09 | 1.632 / 23.3 | asphere |
| 16 | 14.539 | 0.132 | air | asphere |
| 17 | infinity | 0.3 | 1.516 / 64.1 | plane plate |
| 18 | infinity | d18 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | -0.25714254 | 0 | 0 |
| 10 | -0.25714254 | 0 | 0 |
| 11 | 0 | -3.57501E-03 | 1.78739E-04 |
| 12 | 0 | -3.03774E-03 | 2.29538E-04 |
| 13 | 0 | -8.89471E-03 | -2.56115E-04 |
| 14 | 0 | -1.0825E-02 | -4.49265E-05 |
| 15 | 0 | -6.45228E-03 | 5.85058E-05 |
| 16 | 0 | -5.54503E-03 | 1.8642E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.084 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints A10 = 8.00876E-06 for surface 11, the same number as in Table 2. It is left out
  here: without it the rays meet within 3 micrometers over the whole field, with it only within 80.
- The patent prints distances and radii behind the reflecting face with the axis turned round
  (negative distances). Here the path is unfolded: from surface 8 on, the signs of distances, radii
  and aspheric terms are changed.
- Surface 7 is the reflecting face of the prism, tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
