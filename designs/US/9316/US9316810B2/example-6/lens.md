# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-6
- source: US9316810B2
- example: Example 6, Tables 6A to 6E, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 14 to None
- f_number: 2.8
- half_field_deg: 13
- wavelength_um: 0.5876
- reading: AI

## Description

A flat telephoto lens by Apple for phones. A glass prism behind the first two lenses turns the light
by 90 degrees, so that the long lens lies along the phone. It focuses down to 1 m by moving the
front pair of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D1 |
|---|---|---|---|
| 1 | infinity | 14 | 0.8101 |
| 2 | 1000 | not given | 0.9353 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.432 | 1.4878 | 1.544 / 56.1 | element 1, asphere |
| 2 | -427.795 | 0.1249 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 9.016 | 0.4773 | 1.632 / 23.3 | element 2, asphere |
| 5 | 3.744 | D1 | air | asphere |
| 6 | infinity | 2.4 | 1.516 / 64.1 | prism |
| 7 | infinity | 2.4 | 1.516 / 64.1 | prism, fold mirror |
| 8 | infinity | 1.8069 | air |  |
| 9 | -7.617 | 0.4773 | 1.544 / 56.1 | element 3, asphere |
| 10 | 19.736 | 0.2735 | air | asphere |
| 11 | 19.527 | 1.2163 | 1.632 / 23.3 | element 4, asphere |
| 12 | -442.388 | 1.0074 | air | asphere |
| 13 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 14 | infinity | 1.0185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.44067E-04 | 0 | 0 | 0 |
| 2 | 0 | 1.89869E-03 | -7.0258E-05 | 0 | 0 |
| 4 | 0 | 1.59436E-03 | 1.21991E-04 | -1.96237E-05 | 0 |
| 5 | 0 | 3.13985E-03 | 1.08838E-03 | -1.76427E-04 | 4.61768E-05 |
| 9 | 0 | -8.0046E-03 | -7.61401E-05 | 6.72293E-05 | 0 |
| 10 | 0 | -5.50266E-03 | -6.81569E-04 | 8.35284E-05 | 0 |
| 11 | 0 | -4.86978E-03 | -5.07665E-04 | 0 | 0 |
| 12 | 0 | -6.31481E-03 | 1.61244E-04 | -1.96753E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 6, Tables 6A to 6E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 1.0185 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 1.0185 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 13.8 | mm | 0.01 | printed | Table 6A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 7 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
