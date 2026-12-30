# Zoom lens, 11 elements, 29.005 to 58.21 mm, f/2.9 to 5.53

- lens: US5956185A/example-7
- source: US5956185A
- example: Seventh example, TABLE 13 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.005 to 58.21
- f_number: 2.9 to 5.53
- half_field_deg: 37.01 to 20.16
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 11 elements and 2 aspheric surfaces. The focal length is 29.005 to 58.21 mm at f/2.9 to 5.53,
with a half field of 37.01 to 20.16 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 29.005 | 2.9 | 37.01 | 1.0924 | 9.4057 | 5.999 |
| 2 | 58.21 | 5.53 | 20.16 | 7.2598 | 1.1853 | 34.711 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.208 | 1.59 | 1.80518 / 25.46 | element 1 |
| 2 | -26.649 | 0.1 | air |  |
| 3 | -78.298 | 2.2 | 1.497 / 81.61 | element 2 |
| 4 | -19.381 | d4 | air |  |
| 5 | infinity | 2.64 | air | stop |
| 6 | -21.393 | 0.8 | 1.6228 / 56.91 | element 3 |
| 7 | 8.172 | 3.92 | 1.81474 / 37.03 | element 4 |
| 8 | -155.362 | 0.73 | air | asphere |
| 9 | -30.231 | 1.67 | 1.72342 / 37.99 | element 5 |
| 10 | 71.756 | 0.11 | air |  |
| 11 | 52.15 | 2.28 | 1.618 / 63.39 | element 6 |
| 12 | -17.33 | 0.12 | air |  |
| 13 | -85.509 | 5.23 | 1.497 / 81.61 | element 7 |
| 14 | -8.449 | 1.2 | 1.84666 / 23.78 | element 8 |
| 15 | -12.157 | d15 | air |  |
| 16 | -45.641 | 1.85 | 1.84666 / 23.78 | element 9 |
| 17 | -26.07 | 0.12 | air |  |
| 18 | -153.453 | 1.2 | 1.62299 / 58.12 | element 10, asphere |
| 19 | 34.213 | 6.59 | air |  |
| 20 | -15.305 | 1.2 | 1.6968 / 55.46 | element 11 |
| 21 | -61.071 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 192.4417395 | 1.405736527E-04 | 5.934741859E-07 | 2.529970914E-09 | 2.221682217E-11 |
| 18 | -24.04648559 | -4.05395384E-06 | -3.404100952E-08 | 2.900082058E-10 | -1.968864011E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.005 | mm | 0.116 | printed | Seventh example, TABLE 13 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 5.999 | mm | 0.17403 | printed | Seventh example, TABLE 13 in text.md |
| f_2 | focal length | position 2 | 58.21 | mm | 0.233 | printed | Seventh example, TABLE 13 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 34.711 | mm | 0.34926 | printed | Seventh example, TABLE 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
