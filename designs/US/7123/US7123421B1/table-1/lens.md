# Zoom lens, 20 elements, 87 mm, f/2.7

- lens: US7123421B1/table-1
- source: US7123421B1
- example: Table 1 in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87
- f_number: 2.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panavision International, L.P. from the patent "Compact high performance zoom lens
system". It has 20 elements and 2 aspheric surfaces. The focal length is 87 mm at f/2.7.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 13.9.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1063.066 | 3 | 1.8159999999999998 / 46.6 | element 1 |
| 2 | 51.696 | 20.347 | air | asphere |
| 3 | -211.395 | 2.8 | 1.439 / 95 | element 2 |
| 4 | 2053.522 | 0.15 | air |  |
| 5 | 110.458 | 8.881 | 1.8050000000000002 / 25.4 | element 3 |
| 6 | 658.34 | 1.75 | air |  |
| 7 | 123.797 | 10.542 | 1.603 / 65.5 | element 4 |
| 8 | -169.812 | 0.125 | air |  |
| 9 | 116.511 | 2.35 | 1.847 / 23.8 | element 5 |
| 10 | 45.106 | 10.911 | 1.4969999999999999 / 81.6 | element 6 |
| 11 | 873.71 | 0.125 | air |  |
| 12 | 66.583 | 6.872 | 1.8159999999999998 / 46.6 | element 7 |
| 13 | 973.939 | 29.24 | air |  |
| 14 | 151.327 | 1.45 | 1.717 / 47.9 | element 8 |
| 15 | 28.614 | 6.213 | air |  |
| 16 | -115.404 | 1.45 | 1.639 / 55.4 | element 9 |
| 17 | 33.001 | 4.664 | 1.847 / 23.8 | element 10 |
| 18 | -11785.6 | 2.861 | air |  |
| 19 | -40.025 | 1.45 | 1.6139999999999999 / 55 | element 11 |
| 20 | 140.781 | 1 | air |  |
| 21 | 49.273 | 2.549 | 1.883 / 40.8 | element 12 |
| 22 | 110.396 | 1.637 | air |  |
| 23 | infinity | 0.518 | air | stop |
| 24 | 43.816 | 3.253 | 1.4969999999999999 / 81.6 | element 13 |
| 25 | 873.71 | 4.116 | air | asphere |
| 26 | -35.604 | 1.45 | 1.517 / 52.4 | element 14 |
| 27 | 100.434 | 1.681 | air |  |
| 28 | 82.308 | 7.242 | 1.4969999999999999 / 81.6 | element 15 |
| 29 | -35.982 | 0.1 | air |  |
| 30 | 41.224 | 7.435 | 1.439 / 95 | element 16 |
| 31 | -63.519 | 0.1 | air |  |
| 32 | 82.45 | 3.224 | 1.808 / 22.8 | element 17 |
| 33 | -190.474 | 1.45 | 2.0033 / 28.27328 | element 18 |
| 34 | 26.399 | 7.305 | air |  |
| 35 | 201.165 | 1.886 | 1.808 / 22.8 | element 19 |
| 36 | -910.736 | 0.1 | air |  |
| 37 | 35.778 | 5.071 | 1.439 / 95 | element 20 |
| 38 | -576.303 | 67.689 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.0493 | 4.1484E-07 | 1.0025E-11 | 2.9558E-14 | -7.0724E-18 |
| 25 | 0 | 9.4858E-06 | 6.2385E-09 | 5.7827E-12 | 1.0431E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87 | mm | 0.348 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07123421-1.ZMX` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The patent gives the glasses only by name or code: surface 1 816466 (code: index and Abbe number),
  surface 3 439950 (code: index and Abbe number), surface 5 805254 (code: index and Abbe number),
  surface 7 603655 (code: index and Abbe number), surface 9 847238 (code: index and Abbe number),
  surface 10 497816 (code: index and Abbe number), surface 12 816466 (code: index and Abbe number),
  surface 14 717479 (code: index and Abbe number), surface 16 639554 (code: index and Abbe number),
  surface 17 847238 (code: index and Abbe number), surface 19 614550 (code: index and Abbe number),
  surface 21 883408 (code: index and Abbe number), surface 24 497816 (code: index and Abbe number),
  surface 26 517524 (code: index and Abbe number), surface 28 497816 (code: index and Abbe number),
  surface 30 439950 (code: index and Abbe number), surface 32 808228 (code: index and Abbe number),
  surface 33 SLAH79, surface 35 808228 (code: index and Abbe number), surface 37 439950 (code: index
  and Abbe number). The indices and Abbe numbers of named glasses are those of the maker's catalog
  at the d line, from the glass files of ZemaxGlass, not from the patent.
- The Zemax file differs from the patent: thickness of surface 33: 1.45 here, 1.475 there; thickness
  of surface 2: 20.347 here, 20.3447 there.
- This is a zoom lens. Only one position is given here, that of the Zemax file; the patent prints
  the spaces of the others.
- Field: the text prints a maximum image height of about 13.9.
