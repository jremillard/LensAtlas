# Zoom lens, 11 elements, 25.4 to 106.9 mm, f/4.5 to 5.7

- lens: US5768029A/example-4
- source: US5768029A
- example: Example 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.4 to 106.9
- f_number: 4.5 to 5.7
- half_field_deg: 36.005 to 8.845
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus for a 35 mm single-lens reflex camera, 25.4 to 106.9 mm. The groups are
positive, negative, positive and positive; all of them move. Two surfaces are aspheric.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 25.4 | 4.5 | 36.005 | 1 | 21.2889 | 5.9891 | 34.854 |
| 2 | 51.7 | 5.06 | 17.965 | 13.9486 | 9.6535 | 2.6387 | 49.843 |
| 3 | 106.9 | 5.7 | 8.845 | 30.7176 | 1.5 | 1 | 61.773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 247.0706 | 2.4 | 1.80518 / 25.43 | element 1 |
| 2 | 74.0393 | 4.216 | 1.48749 / 70.21 | element 2 |
| 3 | -184.0125 | 0.2 | air |  |
| 4 | 49.0559 | 3.154 | 1.72916 / 54.68 | element 3 |
| 5 | 166.3259 | d5 | air |  |
| 6 | 407.8742 | 1.5 | 1.7725 / 49.6 | element 4 |
| 7 | 16.0577 | 5.394 | air |  |
| 8 | -28.1958 | 1.2 | 1.7725 / 49.6 | element 5 |
| 9 | 54.9009 | 0.2 | air |  |
| 10 | 37.5539 | 2.873 | 1.84666 / 23.78 | element 6 |
| 11 | -78.6995 | d11 | air |  |
| 12 | infinity | 0.8 | air | stop |
| 13 | 38.1316 | 2.511 | 1.56016 / 60.3 | element 7, asphere |
| 14 | -103.8484 | 0.2 | air |  |
| 15 | 22.4272 | 2.68 | 1.48749 / 70.21 | element 8 |
| 16 | 431.8811 | 2.118 | air |  |
| 17 | -26.4421 | 1.2 | 1.80518 / 25.43 | element 9 |
| 18 | -192.5764 | d18 | air |  |
| 19 | 31.9279 | 3.431 | 1.60311 / 60.68 | element 10 |
| 20 | -36.801 | 7.027 | air |  |
| 21 | infinity | 1.212 | 1.79952 / 42.24 | element 11, asphere |
| 22 | 43.9262 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 8.3634E-06 | 1.1592E-08 | 6.8945E-11 | 4.7517E-13 |
| 21 | 0 | -5.2001E-05 | -1.5982E-07 | 4.3993E-11 | -1.5466E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.4 | mm | 0.102 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.854 | mm | 0.1524 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 51.7 | mm | 0.207 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 49.843 | mm | 0.3102 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 106.9 | mm | 0.428 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 61.773 | mm | 0.6414 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the first aspheric term of surface 13 "A_1". It is A4; the lens is sharp with it.
- The diagonal of the picture is 34.6 mm (told in the text).
- The table was read by an AI from the text of the patent and traced before it was taken.
