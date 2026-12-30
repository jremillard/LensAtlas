# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-5
- source: US9316810B2
- example: Example 5, Tables 5A to 5E, in text.md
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
- Stop: 0.75 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D1 |
|---|---|---|---|
| 1 | infinity | 14 | 0.813 |
| 2 | 1000 | not given | 0.9337 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.618 | 1.4878 | 1.544 / 56.1 | element 1, asphere |
| 2 | -59.628 | 0.1219 | air | asphere |
| 3 | 11.979 | 0.4773 | 1.632 / 23.3 | element 2, asphere |
| 4 | 4.374 | D1 | air | asphere |
| 5 | infinity | 2.4 | 1.516 / 64.1 | prism |
| 6 | infinity | 2.4 | 1.516 / 64.1 | prism, fold mirror |
| 7 | infinity | 2.1507 | air |  |
| 8 | -5.178 | 0.4773 | 1.544 / 56.1 | element 3, asphere |
| 9 | 101.937 | 0.1496 | air | asphere |
| 10 | 26.534 | 1.2293 | 1.632 / 23.3 | element 4, asphere |
| 11 | -58.901 | 0.9645 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 13 | infinity | 0.8287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.63077E-05 | 0 | 0 | 0 |
| 2 | 0 | 1.93942E-03 | -6.2848E-05 | 0 | 0 |
| 3 | 0 | 1.49766E-03 | 1.64055E-04 | -1.58262E-05 | 0 |
| 4 | 0 | 2.65386E-03 | 8.18076E-04 | -9.40594E-05 | 2.29745E-05 |
| 8 | 0 | -6.76209E-03 | -1.89354E-04 | 3.63715E-05 | 0 |
| 9 | 0 | -6.07998E-03 | -5.81915E-04 | 6.05979E-05 | 0 |
| 10 | 0 | -6.93739E-03 | -3.61496E-04 | 0 | 0 |
| 11 | 0 | -6.85996E-03 | 1.64325E-04 | -1.49222E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 5, Tables 5A to 5E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.8287 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 0.8287 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 13.8 | mm | 0.01 | printed | Table 5A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
