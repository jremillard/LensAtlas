# Folded telephoto lens for a phone, 5 elements, 14 mm, f/2.8 to 4

- lens: US9557627B2/table-7
- source: US9557627B2
- example: Table 7, in text.md
- type: phone camera lens
- elements: 5
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 4
- object: finite
- focal_length_mm: 14
- f_number: 2.8 to 4
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A folded telephoto lens for a phone by Apple from the patent "Folded camera lens systems". It has 5
elements with 9 aspheric surfaces. The focal length is 14 mm at f/2.8 to 4, with a half field of 13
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

| position | focal length | F-number | half field (deg) | object distance | d16 |
|---|---|---|---|---|---|
| 1 | 14 | 2.8 | 13 | infinity | 1.0691 |
| 2 | not given | 2.8 | 13 | 1000 | 1.2673 |
| 3 | 14 | 4 | 13 | infinity | 1.0699 |
| 4 | not given | 4 | 13 | 1000 | 1.2681 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air |  |
| 2 | infinity | 0.15 | air |  |
| 3 | infinity | 0 | air | stop |
| 4 | 5.473 | 3.7043 | 1.535 / 56.3 | asphere |
| 5 | infinity | 2.8 | 1.535 / 56.3 | plane plate |
| 6 | infinity | 0.1 | air |  |
| 7 | 5.578 | 1.2007 | 1.535 / 56.3 | asphere |
| 8 | -5.507 | 0.1 | air | asphere |
| 9 | -4.623 | 0.6 | 1.636 / 23.9 | asphere |
| 10 | 3.322 | 1.6922 | air | asphere |
| 11 | -13.334 | 0.6 | 1.535 / 56.3 | asphere |
| 12 | 4.709 | 0.132 | air | asphere |
| 13 | 4.257 | 1.7729 | 1.636 / 23.9 | asphere |
| 14 | -11.813 | 1.3651 | air | asphere |
| 15 | infinity | 0.3 | 1.516 / 64.1 | plane plate |
| 16 | infinity | d16 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | -0.27892828 | 0 | 0 | 0 |
| 7 | 0 | -1.25872E-03 | -1.03563E-03 | 7.46783E-05 |
| 8 | 0 | 5.05715E-03 | -1.68662E-03 | 1.76494E-04 |
| 9 | 0 | 1.71304E-02 | -3.29521E-03 | 2.38173E-04 |
| 10 | 0 | 1.34325E-02 | -1.49704E-03 | -5.9549E-05 |
| 11 | 0 | -3.12338E-03 | -5.98911E-06 | 0 |
| 12 | 0 | -9.41394E-03 | -2.13253E-04 | 0 |
| 13 | 0 | -7.26998E-03 | 2.85259E-06 | 0 |
| 14 | 0 | -2.03721E-03 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.084 | printed | lens table in text.md |
| f_3 | focal length | position 3 | 14 | mm | 0.084 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints distances and radii behind the reflecting face with the axis turned round
  (negative distances). Here the path is unfolded: from surface 6 on, the signs of distances, radii
  and aspheric terms are changed.
- Surface 5 is the reflecting face of the prism, tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
