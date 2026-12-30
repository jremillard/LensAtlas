# Zoom lens, 6 elements, 4.593 to 12.88288 mm, f/2.7298 to 4.5086

- lens: US6785056B2/example-6
- source: US6785056B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.593 to 12.88288
- f_number: 2.7298 to 4.5086
- half_field_deg: 28.55 to 11
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Electronic picture taking apparatus having a
zoom lens system". It has 6 elements and 3 aspheric surfaces. The focal length is 4.593 to 12.88288
mm at f/2.7298 to 4.5086, with a half field of 28.55 to 11 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 4.593 | 2.7298 | 28.55 | 15.32489 | 2 | 1.2 |
| 2 | 8.65611 | 3.3922 | 16.1 | 3.88201 | 3.5 | 3.15313 |
| 3 | 12.88288 | 4.5086 | 11 | 1.5 | 11.75031 | 1.72785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.6195 | 0.7 | 1.7725 / 49.6 | element 1 |
| 2 | 6.0587 | 2.7 | air | asphere |
| 3 | 6.9219 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 8.0657 | d4 | air |  |
| 5 | infinity | 1.2 | air | stop |
| 6 | 4.0157 | 1.7 | 1.6935 / 53.21 | element 3, asphere |
| 7 | -70.6293 | 0.2 | air |  |
| 8 | 6.1392 | 0.6 | 1.84666 / 23.78 | element 4 |
| 9 | 2.9613 | d9 | air |  |
| 10 | 9.5613 | 1.5 | 1.48749 / 70.23 | element 5 |
| 11 | 102.2252 | d11 | air |  |
| 12 | -8.1352 | 1.5 | 1.58913 / 61.14 | element 6 |
| 13 | -5.2208 | 0.5 | air | asphere |
| 14 | infinity | 1.6 | 1.54771 / 62.84 |  |
| 15 | infinity | 0.8 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.14 |  |
| 17 | infinity | 1.2088 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -2.1576E-04 | 8.8126E-06 | -4.3302E-07 |
| 6 | 0 | -1.5957E-03 | 2.25E-05 | -1.45E-05 |
| 13 | 0 | 1.762E-03 | -4.1021E-05 | 2.0115E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.593 | mm | 0.0184 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 8.65611 | mm | 0.0346 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 12.88288 | mm | 0.0515 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.2088 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.2088 | mm | 0.05 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.2088 | mm | 0.05 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent also prints the spaces for an object at 20 cm. They are not in the table here.
