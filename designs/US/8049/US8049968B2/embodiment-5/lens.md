# Zoom lens, 18 elements, 70.723 to 388.139 mm, f/4.05 to 5.87

- lens: US8049968B2/embodiment-5
- source: US8049968B2
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.723 to 388.139
- f_number: 4.05 to 5.87
- half_field_deg: 16.92 to 3.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 70.723 to 388.139 mm at f/4.05 to 5.87, with a half field of
16.92 to 3.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17, as in the Zemax file.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d20 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 70.7231 | 4.05 | 16.924 | 2.5 | 51.3031 | 18.8055 | 1.4049 | 18.9608 | 62.011 |
| 2 | 167.0889 | not given | 7.234 | 49.123 | 21.4622 | 10.7526 | 7.7484 | 15.5224 | 93.889 |
| 3 | 388.1393 | 5.87 | 3.128 | 100.5475 | 2 | 0.9318 | 12.6161 | 4.1107 | 119.825 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 341.4865 | 2.3 | 1.8042 / 46.5 | element 1 |
| 2 | 100.0749 | 8.6788 | 1.497 / 81.61 | element 2 |
| 3 | -580.6182 | 0.3 | air |  |
| 4 | 102.6378 | 7.9544 | 1.497 / 81.61 | element 3 |
| 5 | -1349.2717 | d5 | air |  |
| 6 | 250 | 1.7 | 1.63854 / 55.45 | element 4 |
| 7 | 38.5099 | 5.5546 | air |  |
| 8 | -113.582 | 1.3 | 1.48749 / 70.44 | element 5 |
| 9 | 50.7413 | 3.1884 | 1.8061 / 33.27 | element 6 |
| 10 | 154.1035 | d10 | air |  |
| 11 | 83.8353 | 3.7221 | 1.63854 / 55.45 | element 7 |
| 12 | -166.1224 | 1.8375 | air |  |
| 13 | -44.9779 | 1.3078 | 1.83481 / 42.72 | element 8 |
| 14 | 232.9722 | 0.2 | air |  |
| 15 | 59.8407 | 3.972 | 1.84666 / 23.78 | element 9 |
| 16 | -354.681 | 2 | air |  |
| 17 | infinity | d17 | air | stop |
| 18 | 204.1703 | 1.3 | 1.84666 / 23.78 | element 10 |
| 19 | 34.6621 | 6.4963 | 1.64769 / 33.84 | element 11 |
| 20 | -98.0309 | d20 | air |  |
| 21 | -317.9391 | 1.3 | 1.84666 / 23.78 | element 12 |
| 22 | 36.5447 | 10.8707 | 1.63854 / 55.45 | element 13 |
| 23 | -25.8401 | 1.3 | 1.8061 / 33.27 | element 14 |
| 24 | -60.561 | 0.2 | air |  |
| 25 | 59.5597 | 4.6131 | 1.84666 / 23.78 | element 15 |
| 26 | -533.7403 | d26 | air |  |
| 27 | 63.6049 | 1.2 | 1.72 / 50.34 | element 16 |
| 28 | 31.8746 | 3.6172 | air |  |
| 29 | -235.1399 | 4.0756 | 1.78472 / 25.72 | element 17 |
| 30 | -37.4552 | 1.2 | 1.8042 / 46.5 | element 18 |
| 31 | 237.3893 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.7231 | mm | 0.283 | printed | the lens table of Embodiment 5 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 62.011 | mm | 0.248 | printed | the lens table of Embodiment 5 |
| f_2 | focal length | position 2 | 167.0889 | mm | 0.668 | printed | the lens table of Embodiment 5 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 93.889 | mm | 0.376 | printed | the lens table of Embodiment 5 |
| f_3 | focal length | position 3 | 388.1393 | mm | 1.55 | printed | the lens table of Embodiment 5 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 119.825 | mm | 0.479 | printed | the lens table of Embodiment 5 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US008049968_Example05P.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. Prepared by Bill Claff
  (photonstophotos.net). See NOTICE.md. All numbers in this file are the printed ones. The printed
  focal length follows from them.
