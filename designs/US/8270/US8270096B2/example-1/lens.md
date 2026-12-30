# Zoom lens, 5 elements, 4.2 to 15.7 mm

- lens: US8270096B2/example-1
- source: US8270096B2
- example: Tables 1 to 3, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 4.2 to 15.7
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for small cameras by Hon Hai from the patent "Image lens system". It has 5 elements.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | d4 | d9 | d11 |
|---|---|---|---|---|
| 1 | 4.2 | 12.428 | 3.3613 | 1.9525 |
| 2 | 15.7 | 0.6815 | 14.3095 | 1.439 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 114.4 | 0.7 | 1.7725 / 49.62 | element 1 |
| 2 | 5.52 | 1.613 | air |  |
| 3 | 10.86 | 1.32 | 1.8466 / 23.78 | element 2, asphere |
| 4 | 22.199 | d4 | air | asphere |
| 5 | 3.54 | 1.1417 | 1.7433 / 49.325 | element 3, asphere |
| 6 | -29.0738 | 0.066 | air | asphere |
| 7 | 5.51 | 0.989 | 1.9228 / 20.884 | element 4 |
| 8 | 2.42 | 0.558 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 23.815 | 1.3667 | 1.6967 / 56.42 | element 5 |
| 11 | -14.8019 | d11 | air |  |
| 12 | infinity | 0.3 | 1.5168 / 64.167 | filter |
| 13 | infinity | 0.3 | air |  |
| 14 | infinity | 0.5 | 1.5168 / 64.167 | cover glass |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.891247 | -5.50292627E-04 | -3.90081893E-05 | 2.22517662E-06 | -3.29480912E-08 | -8.88537388E-11 | 1.18244619E-10 | -5.75716349E-12 |
| 4 | 1.371508 | -7.79519566E-04 | -3.17852908E-05 | 2.57527394E-06 | -1.09806363E-07 | 6.05255361E-09 | -1.85306142E-10 | -6.48843465E-13 |
| 5 | -3.38292 | 7.61616608E-03 | -5.01392006E-04 | -4.92792716E-05 | 4.20706002E-05 | -1.02950127E-05 | 1.42880302E-06 | -1.01939687E-07 |
| 6 | -147.4572 | 1.79622017E-04 | 5.94625391E-04 | -6.00809753E-04 | 2.90545574E-04 | -7.2952915E-05 | 9.23481619E-06 | -4.81524134E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.2 | mm | 0.0168 | printed | lens table of Tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 15.7 | mm | 0.0628 | printed | lens table of Tables 1 to 3 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 0.4 | mm | 0.05 | printed | table 1 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 5 is printed as 3.45. With it the focal lengths are 4.05 and 16.23 mm and
  the image is up to 2.3 mm away from its plane. With 3.54 (two digits exchanged) the printed 4.2
  and 15.7 mm follow, the image falls on its plane at both settings and is sharp. So 3.54 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
