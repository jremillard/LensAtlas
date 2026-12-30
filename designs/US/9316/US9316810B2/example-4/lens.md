# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-4
- source: US9316810B2
- example: Example 4, Tables 4A to 4E, in text.md
- type: miniature camera lens
- elements: 4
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

A flat telephoto lens by Apple for phones. A mirror behind the first two lenses turns the light by
90 degrees, so that the long lens lies along the phone. It focuses down to 1 m by moving the front
pair of lenses.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.95 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D1 |
|---|---|---|---|
| 1 | infinity | 14 | 1.058 |
| 2 | 1000 | not given | 1.2608 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.546 | 1.2116 | 1.544 / 56.1 | element 1, asphere |
| 2 | 34.706 | 0.1 | air | asphere |
| 3 | 4.185 | 0.3304 | 1.632 / 23.3 | element 2, asphere |
| 4 | 2.57 | D1 | air | asphere |
| 5 | infinity | 2.6 | air |  |
| 6 | infinity | 2.6 | air | fold mirror |
| 7 | infinity | 1.1685 | air |  |
| 8 | 6.125 | 0.8 | 1.544 / 56.1 | element 3, asphere |
| 9 | 3.838 | 0.605 | air | asphere |
| 10 | 6.139 | 1.2406 | 1.632 / 23.3 | element 4, asphere |
| 11 | 7.239 | 0.2353 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 13 | infinity | 1.4007 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.54385086 | -8.97071E-04 | -9.60216E-04 | 2.3645E-04 | -3.98644E-05 | 1.86235E-06 | 0 |
| 2 | 0 | 1.91639E-03 | -4.30535E-04 | 2.98399E-05 | 1.79192E-05 | -5.17362E-06 | 4.6395E-07 |
| 3 | 0 | -4.17807E-03 | 1.73786E-04 | 8.87137E-06 | 0 | 0 | 0 |
| 4 | 0 | -5.31055E-03 | -9.65246E-04 | 5.62061E-04 | -1.21186E-04 | 8.07452E-06 | 0 |
| 8 | 0 | -3.50794E-03 | -3.67081E-04 | 3.26907E-05 | -1.51614E-07 | 0 | 0 |
| 9 | 0 | -4.52217E-03 | -3.9648E-04 | 1.67156E-05 | 0 | 0 | 0 |
| 10 | 0 | -5.45284E-03 | 2.82832E-04 | -3.06431E-05 | 0 | 0 | 0 |
| 11 | 0 | -7.8053E-03 | 2.50679E-04 | -1.58616E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 4, Tables 4A to 4E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 1.4007 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 1.4007 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 13.65 | mm | 0.01 | printed | Table 4A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
