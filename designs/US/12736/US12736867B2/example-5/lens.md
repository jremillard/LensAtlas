# Short-throw projection lens with a mirror, 162 times, example 5

- lens: US12736867B2/example-5
- source: US12736867B2
- example: Tables 13 to 15 in text.md
- type: projection lens with mirror
- elements: 17
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Projection lens for three liquid crystal panels with 17 lenses and an aspheric concave mirror, for a
screen 251 to 522 mm away. By Seiko Epson Corporation, from the patent "Projection system and
projector with intermediate image formed between first and second optical systems".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 12.2 from surface 1.
- Stop: surface 14.
- Numerical aperture at the object 0.25.
- Field: object heights up to 11.8.
- Image: surface 35, plane.

| position | focal length | d19 | d23 | d27 | d29 | d31 | d34 |
|---|---|---|---|---|---|---|---|
| 1 | 2.102 | 11.193 | 5.01 | 2.2028 | 23.0903 | 44.1638 | -330 |
| 2 | 2.0933 | 10.9632 | 3.9219 | 3.0054 | 23.6418 | 44.1529 | -251 |
| 3 | 2.1121 | 11.4774 | 6.6042 | 1.0238 | 22.382 | 44.1978 | -522 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 29.8 | 1.51633 / 64.14 | prism |
| 2 | sphere | infinity | 0.5 | air |  |
| 3 | even asphere | 22.9735 | 11.7215 | 1.497 / 81.54 | element 1 |
| 4 | even asphere | -33.2895 | 0.1 | air |  |
| 5 | sphere | 26.2193 | 7.7263 | 1.497 / 81.54 | element 2 |
| 6 | sphere | -50.8538 | 1 | 1.883 / 40.76 | cemented, element 3 |
| 7 | sphere | 20.2462 | 0.3 | air |  |
| 8 | sphere | 16.9814 | 6.024 | 1.48749 / 70.24 | element 4 |
| 9 | sphere | -124.4574 | 0.2 | air |  |
| 10 | sphere | 32.735 | 3.3679 | 1.71736 / 29.5 | element 5 |
| 11 | sphere | -25.9116 | 1 | 1.90043 / 37.37 | cemented, element 6 |
| 12 | sphere | 15.3594 | 0.1 | air |  |
| 13 | sphere | 15.2275 | 8.2099 | 1.528662 / 66.32 | element 7 |
| 14 | sphere | -23.679 | 2.287 | air | stop |
| 15 | even asphere | -46.6839 | 1.0327 | 1.83481 / 42.74 | element 8 |
| 16 | even asphere | 54.0682 | 11.9219 | air |  |
| 17 | sphere | -33.319 | 1 | 1.487 / 70.4 | element 9 |
| 18 | sphere | 55.6504 | 5.9211 | 1.731376 / 31.94 | cemented, element 10 |
| 19 | sphere | -29.2968 | d19 | air |  |
| 20 | sphere | 35.3086 | 11.2891 | 1.718036 / 38.17 | element 11 |
| 21 | sphere | -42.2683 | 0.8662 | air |  |
| 22 | sphere | -36.6046 | 2 | 2.001 / 29.13 | element 12 |
| 23 | sphere | 60.6219 | d23 | air |  |
| 24 | sphere | 70.1228 | 6.9671 | 1.738209 / 26.64 | element 13 |
| 25 | sphere | -134.4173 | 4.1428 | air |  |
| 26 | sphere | -42.6546 | 1 | 1.92286 / 20.88 | element 14 |
| 27 | sphere | -137.6019 | d27 | air |  |
| 28 | even asphere | -29.6454 | 4 | 1.5311 / 56 | element 15 |
| 29 | even asphere | 66.4079 | d29 | air |  |
| 30 | even asphere | 38.1592 | 4 | 1.5311 / 56 | element 16 |
| 31 | even asphere | 18.142 | d31 | air |  |
| 32 | even asphere | -30.2098 | -63.2541 | mirror | mirror |
| 33 | even asphere | 60.8785 | -5 | 1.5311 / 56 | element 17 |
| 34 | even asphere | 61.2471 | d34 | air |  |
| 35 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.63480782 | -7.32862E-06 | 3.87175E-09 | -8.25724E-12 | 0 | 0 | 0 | 0 |
| 4 | -2.48946482 | 3.44263E-06 | -2.84167E-09 | -7.48747E-14 | 0 | 0 | 0 | 0 |
| 15 | 0 | -3.89105E-05 | -5.21407E-07 | 1.29913E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | -1.772E-05 | -4.8695E-07 | 3.0249E-09 | 0 | 0 | 0 | 0 |
| 28 | -9.78559876 | 3.43097E-05 | -8.03187E-08 | 1.40155E-10 | -1.52336E-13 | 7.86163E-17 | 0 | 0 |
| 29 | -2.871274538 | -1.60433E-06 | -4.23005E-08 | 8.63706E-11 | -1.2675E-13 | 8.50866E-17 | 0 | 0 |
| 30 | -60 | -9.59108E-05 | 2.43009E-07 | -5.91725E-10 | 8.3338E-13 | -4.33376E-16 | 0 | 0 |
| 31 | -10.9483185 | -9.87546E-05 | 2.72413E-07 | -5.93614E-10 | 6.92345E-13 | -2.93433E-16 | 0 | 0 |
| 32 | -0.64479181 | 6.61313E-06 | -1.06166E-08 | 1.45898E-11 | -1.16075E-14 | 5.50232E-18 | -1.43605E-21 | 1.62643E-25 |
| 33 | 0.161497477 | 2.69495E-07 | -1.66173E-10 | 5.9918E-15 | -1.37056E-18 | -6.32794E-21 | 8.94218E-24 | -2.52469E-27 |
| 34 | -1.23384873 | 7.00456E-06 | -1.28849E-08 | 1.07206E-11 | -4.93645E-15 | 1.32277E-18 | -1.93E-22 | 1.19489E-26 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| y | height of the picture on the screen (magnification 162 times the object height) | position 1, object height 11.8 | 1916 | mm | 3 | printed | Data of the projection system 3E in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light goes from the liquid crystal panel to the screen, as in the patent. A real picture lies
  between the lenses and the mirror.
- Position 1 is the standard distance of the screen, 2 the short one, 3 the long one (330, 251, 522
  mm).
- By real rays the panel point 11.8 mm from the axis reaches the screen 1915.7 mm from the axis
  (printed 1916); the picture is sharp to about 1 mm there.
- The picture lies on one side of the axis only, and the lens behind the mirror is cut accordingly:
  only the part on the side of the light counts.
- The glasses are printed by name or by a code of index and Abbe number. The numbers for the names
  (OHARA, HOYA; ZEON E48R) are from the glass catalogs.
- Planes without a function in the table are left out and their spaces added.
- The table was read by an AI from the text of the patent and traced before it was taken.
