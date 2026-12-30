# Cinema zoom lens with an intermediate image, 39 elements, 7.428 to 2050.042 mm, f/1.949 to 14.5

- lens: US7012759B2/fig-65
- source: US7012759B2
- example: Tables for Figs. 65 and 66 in text.md
- type: cinema zoom lens
- elements: 39
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 13
- object: finite
- focal_length_mm: -4776.501 to -7.428
- f_number: 1.949 to 5.6
- wavelength_um: 0.5876
- reading: AI

## Description

A cinema zoom lens by Panavision from the patent "Zoom lens system". It has a very large zoom range,
about 276 to 1: a first zoom part makes an intermediate image, and a second zoom part behind it
magnifies this image. It has 39 elements and 2 aspheric surfaces and one diffractive surface. The
table gives 13 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 30.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.65.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | d3 | d5 | d9 | d15 | d22 | d29 | d48 | d54 | d81 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -7.428 | infinity | 1.949 | 18.151 | 6.399 | 71.409 | 1.35 | 319.66 | 9.625 | 1.498 | 63.257 | 0 |
| 2 | -12.285 | 5322.63 | 1.949 | 48.521 | 10.135 | 37.303 | 67.051 | 247.857 | 15.727 | 1.498 | 63.257 | 0 |
| 3 | -19.009 | 2499.896 | 1.949 | 79.959 | 15 | 1 | 110.745 | 197.854 | 22.036 | 1.498 | 63.257 | 0 |
| 4 | -32.781 | infinity | 1.949 | 18.151 | 6.399 | 71.409 | 155.094 | 142.79 | 32.751 | 1.498 | 63.257 | 0 |
| 5 | -65.564 | 5322.63 | 1.949 | 48.521 | 10.135 | 37.303 | 189.151 | 92.653 | 48.83 | 1.498 | 63.257 | 0 |
| 6 | -93.1 | infinity | 2.01 | 18.151 | 6.399 | 71.409 | 203.856 | 65.474 | 61.304 | 2.823 | 61.933 | 0 |
| 7 | -144.823 | 5322.63 | 2.09 | 48.521 | 10.135 | 37.303 | 210.392 | 50.046 | 70.197 | 4.711 | 60.044 | 0 |
| 8 | -206.03 | infinity | 2.36 | 18.151 | 6.399 | 71.409 | 215.814 | 33.074 | 81.746 | 9.572 | 55.183 | 0 |
| 9 | -486.383 | 5322.63 | 2.84 | 48.521 | 10.135 | 37.303 | 218.878 | 24.338 | 87.419 | 14.559 | 50.196 | 0 |
| 10 | -715.335 | infinity | 5.6 | 18.151 | 6.399 | 71.409 | 223.339 | 10.235 | 97.063 | 31.08 | 33.675 | 0 |
| 11 | -2050.042 | infinity | 14.5 | 18.151 | 6.399 | 71.409 | 224.98 | 1.719 | 103.934 | 63.536 | 1.22 | 0 |
| 12 | -4776.501 | 8708.002 | 14.5 | 37.472 | 8.77 | 49.718 | 224.98 | 1.719 | 103.934 | 63.536 | 1.22 | 0 |
| 13 | -1890.393 | 5322.63 | 5.6 | 48.521 | 10.135 | 37.303 | 223.339 | 10.235 | 97.063 | 31.08 | 33.675 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 50 | air |  |
| 2 | -617.93 | 5.2 | 1.7432 / 49.34 | S-LAM60, element 1 |
| 3 | 425.207 | d3 | air |  |
| 4 | -2291.78 | 4.9 | 1.80518 / 25.43 | S-TIH6, element 2 |
| 5 | 545.459 | d5 | air |  |
| 6 | 961.467 | 19.482 | 1.5168 / 64.17 | diffractive, BK7, element 3 |
| 7 | -607.161 | 0.73 | air |  |
| 8 | 1355.262 | 12.601 | 1.5168 / 64.17 | BK7, element 4 |
| 9 | -1118.653 | d9 | air |  |
| 10 | 986.31 | 20.386 | 1.497 / 81.55 | S-FPL51, element 5 |
| 11 | -502.874 | 0.73 | air |  |
| 12 | 343.826 | 21.232 | 1.497 / 81.55 | S-FPL51, element 6 |
| 13 | 64586.45 | 0.73 | air |  |
| 14 | 181.736 | 24.15 | 1.43875 / 94.95 | S-FPL53, element 7 |
| 15 | 476.848 | d15 | air |  |
| 16 | 208.678 | 3.12 | 1.7725 / 49.6 | S-LAH66, element 8 |
| 17 | 40.147 | 6.111 | air | asphere |
| 18 | 67.136 | 3.15 | 1.816 / 46.62 | S-LAH59, element 9 |
| 19 | 56.87 | 14.527 | air |  |
| 20 | -98.69 | 2.73 | 1.7725 / 49.6 | S-LAH66, element 10 |
| 21 | 90.992 | 12.506 | 1.84666 / 23.78 | S-TIH53, element 11 |
| 22 | -174.619 | d22 | air |  |
| 23 | 764.771 | 14.926 | 1.456 / 90.29 | S-FPL52, element 12 |
| 24 | -66.842 | 0.4 | air |  |
| 25 | 133.738 | 17.704 | 1.497 / 81.55 | S-FPL51, element 13 |
| 26 | -69.988 | 3.1 | 1.801 / 34.97 | S-LAM66, element 14 |
| 27 | -1580.221 | 0.4 | air |  |
| 28 | 65.214 | 9.613 | 1.51742 / 52.43 | S-NSL36, element 15 |
| 29 | 129.561 | d29 | air |  |
| 30 | infinity | 8.811 | air | stop |
| 31 | -36.392 | 2.044 | 1.60311 / 60.64 | S-BSM14, element 16, asphere |
| 32 | -425.016 | 6.131 | air |  |
| 33 | -43.308 | 5.233 | 1.84666 / 23.78 | S-TIH53, element 17 |
| 34 | -33.861 | 0.2 | air |  |
| 35 | 47.203 | 13.98 | 1.497 / 81.55 | S-FPL51, element 18 |
| 36 | -41.565 | 2.4 | 1.801 / 34.97 | S-LAM66, element 19 |
| 37 | -56.845 | 0.2 | air |  |
| 38 | -109.533 | 1.95 | 1.80437 / 39.6 | S-LAH63, element 20 |
| 39 | 31.532 | 10.159 | 1.497 / 81.55 | S-FPL51, element 21 |
| 40 | -173.403 | 45.721 | air |  |
| 41 | 47.891 | 4.513 | 1.8061 / 40.93 | S-LAH53, element 22 |
| 42 | -2514.287 | 41.843 | air |  |
| 43 | -23.807 | 9.483 | 1.816 / 46.62 | S-LAH59, element 23 |
| 44 | -24.61 | 12.719 | air |  |
| 45 | 61.223 | 3.114 | 1.497 / 81.55 | S-FPL51, element 24 |
| 46 | -45.071 | 0.15 | air |  |
| 47 | 24.918 | 3.242 | 1.61404 / 55.01 | S-BSM9, element 25 |
| 48 | -516.606 | d48 | air |  |
| 49 | -72.073 | 1.059 | 1.651 / 56.18 | S-LAL54, element 26 |
| 50 | 23.513 | 2.783 | air |  |
| 51 | -18.951 | 0.9 | 1.816 / 46.62 | S-LAH59, element 27 |
| 52 | -57.174 | 1.347 | air |  |
| 53 | -21.15 | 21.292 | 1.834 / 37.16 | S-LAH60, element 28 |
| 54 | -31.181 | d54 | air |  |
| 55 | -138.459 | 4.401 | 1.56872 / 63.12 | S-BAL22, element 29 |
| 56 | -75.648 | 0.3 | air |  |
| 57 | 606.713 | 5.842 | 1.497 / 81.55 | S-FPL51, element 30 |
| 58 | -96.488 | 0.3 | air |  |
| 59 | 113.288 | 7.382 | 1.497 / 81.55 | S-FPL51, element 31 |
| 60 | -97.742 | 2.5 | 1.80518 / 25.43 | S-TIH6, element 32 |
| 61 | -366.723 | 0.3 | air |  |
| 62 | 400 | 0 | air |  |
| 63 | 38.76 | 8.585 | 1.456 / 90.29 | S-FPL52, element 33 |
| 64 | 269.438 | 5.901 | air |  |
| 65 | 115 | 0.45 | air |  |
| 66 | 94.072 | 1.77 | 1.651 / 56.18 | S-LAL54, element 34 |
| 67 | 35.982 | 7 | air |  |
| 68 | -90.502 | 2.01 | 1.71298 / 53.88 | S-LAL8, element 35 |
| 69 | 29.972 | 6.15 | 1.84666 / 23.78 | S-TIH53, element 36 |
| 70 | 82.308 | 2.725 | air |  |
| 71 | 79 | 9.67 | air |  |
| 72 | 76.232 | 6.1 | 1.618 / 63.33 | S-PHM52, element 37 |
| 73 | -75.003 | 0.761 | air |  |
| 74 | 45.42 | 7.17 | 1.4875 / 70.25 | S-FSL5, element 38 |
| 75 | -45.317 | 1.5 | 1.84666 / 23.78 | S-TIH53, element 39 |
| 76 | 348.342 | 18.544 | air |  |
| 77 | infinity | 13.2 | 1.51632 / 64.16 | plate, S-BSL7 |
| 78 | infinity | 2 | air |  |
| 79 | infinity | 33 | 1.60859 / 46.44 | plate, BAF52 |
| 80 | infinity | 0 | air |  |
| 81 | infinity | d81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | -0.3564029 | -8.0682741E-07 | -2.1510889E-10 | -6.366485E-14 | -3.893787E-18 |
| 31 | 0.4304792 | 9.5769727E-07 | 1.313185E-09 | -1.455922E-12 | 3.195364E-15 |

| surface | C2 | C4 | C6 | C8 | C10 |
|---|---|---|---|---|---|
| 6 | -3.5625319E-06 | -2.5556912E-10 | 4.7504083E-14 | -4.6988986E-18 | 1.4124826E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 0 | mm | 0.15 | printed | Tables for Figs. 65 and 66 in text.md |
| f_4 | focal length | position 4 | -32.781 | mm | 0.131 | printed | Tables for Figs. 65 and 66 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 0 | mm | 0.15 | printed | Tables for Figs. 65 and 66 in text.md |
| f_6 | focal length | position 6 | -93.1 | mm | 0.372 | printed | Tables for Figs. 65 and 66 in text.md |
| bf_6 | paraxial focus from the last surface | position 6 | 0 | mm | 0.15 | printed | Tables for Figs. 65 and 66 in text.md |
| f_7 | focal length | position 7 | -144.823 | mm | 0.579 | printed | Tables for Figs. 65 and 66 in text.md |
| f_8 | focal length | position 8 | -206.03 | mm | 0.824 | printed | Tables for Figs. 65 and 66 in text.md |
| bf_8 | paraxial focus from the last surface | position 8 | 0 | mm | 0.15 | printed | Tables for Figs. 65 and 66 in text.md |
| f_10 | focal length | position 10 | -715.335 | mm | 2.86 | printed | Tables for Figs. 65 and 66 in text.md |
| bf_10 | paraxial focus from the last surface | position 10 | 0 | mm | 0.15 | printed | Tables for Figs. 65 and 66 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens makes an intermediate image and images it again, so the last image is upright and the
  focal length is negative. The patent prints the focal lengths without the sign.
- The table gives the names of the glasses only. The index and the Abbe number are those of the
  glass catalogs of the makers (Ohara, Schott, Hoya).
- The added phase of the diffractive surface 6 is printed in radians, as A1 p^2 + A2 p^4 and so on,
  with p in mm. C2, C4 and so on are these numbers times the wavelength (0.5876 um) divided by 2 pi.
  Without the diffractive surface the long focal lengths are far off, with it they fit; so the unit
  and the sign are right.
- The focal length is not an expected value at position 1 (printed -7.428, calculated -7.3894),
  position 2 (printed -12.285, calculated -12.231), position 3 (printed -19.009, calculated
  -19.317), position 5 (printed -65.564, calculated -64.675), position 9 (printed -486.383,
  calculated -489.32), position 11 (printed -2050.042, calculated -2063.2), position 12 (printed
  -4776.501, calculated 3523), position 13 (printed -1890.393, calculated 1741). At such positions a
  change in the fifth decimal of an index shifts it, or the patent prints the value for an object at
  infinity.
- The image plane is the printed one. The paraxial focus is behind it (positive) or in front of it
  by 0.89 mm at position 9, 0.44 mm at position 11, 36.72 mm at position 12, 5.09 mm at position 13.
- The object distance is measured from surface 1, a flat surface without effect 50 mm in front of
  the first lens.
- A4 of surface 17 is printed as -8.6827410e-007; -8.06827410e-007 is used (a lost zero): the same
  surface has -8.06827e-07 in the table for Figs. 10 to 62, and with it light on the axis comes
  together at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
