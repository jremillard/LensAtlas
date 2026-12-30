# Zoom lens, 11 elements, 39.151 to 101.998 mm, f/2.9 to 6.86

- lens: US5956185A/example-8
- source: US5956185A
- example: Eighth example, TABLE 15 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39.151 to 101.998
- f_number: 2.9 to 6.86
- half_field_deg: 29.19 to 11.87
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Compact camera zoom lens system".
It has 11 elements and 1 aspheric surface. The focal length is 39.151 to 101.998 mm at f/2.9 to
6.86, with a half field of 29.19 to 11.87 degrees. The table gives 2 positions.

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
| 1 | 39.151 | 2.9 | 29.19 | 1.0002 | 15.3002 | 7.799 |
| 2 | 101.998 | 6.86 | 11.87 | 13.3102 | 1 | 64.378 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.079 | 1.24 | 1.7552 / 27.53 | element 1 |
| 2 | -36.946 | 0.1 | air |  |
| 3 | -460.172 | 2.22 | 1.497 / 81.61 | element 2 |
| 4 | -25.636 | d4 | air |  |
| 5 | infinity | 4.46 | air | stop |
| 6 | -23.767 | 0.8 | 1.6228 / 56.91 | element 3 |
| 7 | 10.426 | 4.6 | 1.81474 / 33.64 | element 4 |
| 8 | 183.48 | 1.07 | air | asphere |
| 9 | -44.482 | 2.33 | 1.6779 / 55.52 | element 5 |
| 10 | -163.268 | 0.15 | air |  |
| 11 | 129.905 | 5 | 1.618 / 63.39 | element 6 |
| 12 | -25.942 | 0.12 | air |  |
| 13 | 323.496 | 5.18 | 1.497 / 81.61 | element 7 |
| 14 | -11.925 | 1.08 | 1.84666 / 23.78 | element 8 |
| 15 | -18.549 | d15 | air |  |
| 16 | infinity | 2.68 | 1.84666 / 23.78 | element 9 |
| 17 | -45.045 | 0.12 | air |  |
| 18 | -208.847 | 1.4 | 1.8042 / 46.5 | element 10 |
| 19 | 39.665 | 6.8 | air |  |
| 20 | -19.405 | 1.5 | 1.8042 / 46.5 | element 11 |
| 21 | -57.51 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -100 | 4.971736374E-05 | 9.326790423E-08 | 4.473904272E-10 | 3.85668185E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.151 | mm | 0.157 | printed | Eighth example, TABLE 15 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7.799 | mm | 0.234906 | printed | Eighth example, TABLE 15 in text.md |
| f_2 | focal length | position 2 | 101.998 | mm | 0.408 | printed | Eighth example, TABLE 15 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 64.378 | mm | 0.611988 | printed | Eighth example, TABLE 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The conic constant of surface 8 is printed as 0.1000000000000E + 3. Used here: -100. With the
  printed sign the edge of the light misses the focus by 1.3 mm and 7.7 mm; with the minus sign the
  lens is as sharp as the other examples.
- The table was read by an AI from the text of the patent and traced before it was taken.
