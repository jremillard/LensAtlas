# Folded phone telephoto lens, 4 elements, 14 mm, f/2.8

- lens: US9316810B2/example-10
- source: US9316810B2
- example: Example 10, Tables 10A to 10E, in text.md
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
90 degrees, so that the long lens lies along the phone. It focuses down to 1 m by moving the sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: 0.69 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13 degrees.
- Image plane at the printed distance, the last thickness.

| position | object distance | focal length | D1 |
|---|---|---|---|
| 1 | infinity | 14 | 0.9992 |
| 2 | 1000 | not given | 1.1938 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.277 | 1.2058 | 1.544 / 56.1 | element 1, asphere |
| 2 | -27.57 | 0.2 | air | asphere |
| 3 | 13.055 | 0.45 | 1.632 / 23.3 | element 2, asphere |
| 4 | 4.815 | 0.6684 | air | asphere |
| 5 | infinity | 2.6 | air |  |
| 6 | infinity | 2.6 | air | fold mirror |
| 7 | infinity | 0.75 | air |  |
| 8 | -28.651 | 0.55 | 1.544 / 56.1 | element 3, asphere |
| 9 | 10.973 | 0.8447 | air | asphere |
| 10 | 4.812 | 1.3 | 1.632 / 23.3 | element 4, asphere |
| 11 | 5.215 | 0.8403 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 | filter |
| 13 | infinity | D1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.17051019 | -8.658E-04 | -6.879E-04 | 1.88217E-04 | -3.48494E-05 | 2.00098E-06 | 0 |
| 2 | 0 | 2.95689E-03 | -2.62826E-04 | -1.54736E-05 | 1.50074E-05 | -3.12495E-06 | 2.81509E-07 |
| 3 | 0 | -2.95054E-03 | 2.89846E-04 | -6.59856E-06 | 0 | 0 | 0 |
| 4 | 0 | -3.78752E-03 | -3.68603E-04 | 4.42156E-04 | -9.03606E-05 | 6.61024E-06 | 0 |
| 8 | 0 | -1.25192E-02 | -4.2279E-04 | -4.19747E-05 | 0 | 0 | 0 |
| 9 | 0 | -1.05552E-02 | -3.05385E-04 | 2.00649E-05 | 0 | 0 | 0 |
| 10 | 0 | -3.96238E-03 | 1.352E-04 | -3.91503E-06 | 0 | 0 | 0 |
| 11 | 0 | -5.72695E-03 | 3.44193E-04 | -8.76331E-06 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14 | mm | 0.056 | printed | lens table of Example 10, Tables 10A to 10E in text.md |
| im_1 | paraxial image distance from the last surface | position 1 | 0.9992 | mm | 0.03 | printed | last thickness of the table |
| im_2 | paraxial image distance from the last surface | position 2 | 1.1938 | mm | 0.04 | printed | last thickness of the table, near object |
| total_length | surface 1 to the image, along the light | position 1 | 13.31 | mm | 0.01 | printed | Table 10A in text.md: TTL |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is unfolded: the mirror at surface 6 stands straight across the light, and the signs of
  all radii, distances and aspheric terms behind it are turned round. In the patent the mirror is
  tilted by 45 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
