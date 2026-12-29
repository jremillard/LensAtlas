# Zoom lens, 23 elements, 15.3 to 49.2 mm, f/2.2

- lens: US6122111A/table-1
- source: US6122111A
- example: Table 1 in text.md
- type: zoom lens
- elements: 23
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 15.3 to 49.2
- f_number: 2.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panavision, Inc. from the patent "High performance zoom lens system". It has 23
elements and 2 aspheric surfaces. The focal length is 15.3 to 49.2 mm at f/2.2. The table gives 4
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 22, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 14.45.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d9 | d19 | d38 |
|---|---|---|---|---|---|
| 1 | 15.3 | 2.2 | 0.109 | 81.386 | 0.1 |
| 2 | 23.9 | 2.2 | 27.982 | 26.018 | 27.592 |
| 3 | 42.5 | 2.2 | 9.423 | 3.205 | 68.959 |
| 4 | 49.2 | 2.2 | 0.1 | 0.971 | 80.521 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 218.818 | 5 | 1.438 / 95 | element 1 |
| 2 | 38.506 | 23.534 | air | asphere |
| 3 | 222.116 | 3.8 | 1.6179999999999999 / 63.4 | element 2 |
| 4 | 43.328 | 5.3 | air |  |
| 5 | 51.336 | 15.592 | 1.805177 / 25.435012 | element 3 |
| 6 | 77.033 | 0.1 | air |  |
| 7 | 43.19 | 7.697 | 1.438 / 95 | element 4 |
| 8 | 55.573 | 4.431 | air |  |
| 9 | infinity | d9 | air |  |
| 10 | 129.546 | 5.181 | 1.636358 / 35.376536 | element 5 |
| 11 | -318.127 | 2.2 | 1.804398 / 39.581254 | element 6 |
| 12 | 97.742 | 3.871 | air |  |
| 13 | -515.815 | 2.17 | 1.762001 / 40.100947 | element 7 |
| 14 | 86.505 | 0.7 | air |  |
| 15 | 44.464 | 3.56 | 1.846658 / 23.885544 | element 8 |
| 16 | 56.665 | 2 | 1.806098 / 40.948508 | element 9 |
| 17 | 38.814 | 1.38 | air |  |
| 18 | 47.058 | 3.799 | 1.805177 / 25.435012 | element 10 |
| 19 | 70.812 | d19 | air |  |
| 20 | 73.576 | 5.284 | 1.617999 / 63.386441 | element 11 |
| 21 | -467.06 | 1.3 | air |  |
| 22 | infinity | 1.32 | air | stop |
| 23 | 64.719 | 4.599 | 1.617999 / 63.386441 | element 12 |
| 24 | 280.545 | 6.476 | air |  |
| 25 | -44.031 | 2.15 | 1.804 / 46.575911 | element 13 |
| 26 | -276.492 | 0.1 | air |  |
| 27 | 104.569 | 11.912 | 1.43875 / 94.960437 | element 14 |
| 28 | -45.864 | 0.1 | air |  |
| 29 | -125.907 | 2.2 | 1.733997 / 51.488026 | element 15 |
| 30 | 63.152 | 4.979 | air |  |
| 31 | 14624 | 2.25 | 1.720467 / 34.716156 | element 16 |
| 32 | 84.356 | 9.972 | 1.603001 / 65.479908 | element 17 |
| 33 | -87.065 | 0.1 | air |  |
| 34 | 88.905 | 2.55 | 1.521 / 52.6 | element 18 |
| 35 | 56.43 | 14.288 | 1.43875 / 94.960437 | element 19 |
| 36 | -114.09 | 0.1 | air |  |
| 37 | 84.019 | 6.824 | 1.720002 / 46.035166 | element 20 |
| 38 | 391.268 | d38 | air |  |
| 39 | infinity | 0.6 | air |  |
| 40 | 1395.656 | 2.527 | 1.784718 / 25.712726 | element 21 |
| 41 | -105.898 | 0.1 | air |  |
| 42 | -220.862 | 1.8 | 1.901355 / 31.550244 | element 22 |
| 43 | 72.073 | 0.911 | air | asphere |
| 44 | 128.877 | 3.169 | 1.720002 / 46.035166 | element 23 |
| 45 | -118.373 | 53.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.5066 | 2.0962E-06 | -7.9395E-10 | 6.1324E-13 | -2.8537E-16 | 3.1072E-20 |
| 43 | -2.2286 | 2.2871E-06 | -2.1575E-09 | 9.2167E-12 | -1.2856E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | the text next to Table 1 |
| f_2 | focal length | position 2 | 23.9 | mm | 0.0956 | printed | the text next to Table 1 |
| f_3 | focal length | position 3 | 42.5 | mm | 0.17 | printed | the text next to Table 1 |
| f_4 | focal length | position 4 | 49.2 | mm | 0.197 | printed | the text next to Table 1 |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 53.3 | mm | 0.213 | printed | the lens table of Table 1 |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.3 | mm | 0.213 | printed | the lens table of Table 1 |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 53.3 | mm | 0.213 | printed | the lens table of Table 1 |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 53.3 | mm | 0.213 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US06122111.zmx` from the page [zooms](https://www.lens-designs.com/photographic-zooms) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal lengths follow from them.
- The patent gives the glasses only by name or code: surface 1 438950 (code: index and Abbe number),
  surface 3 618634 (code: index and Abbe number), surface 5 PBH6W, surface 7 438950 (code: index and
  Abbe number), surface 10 PBM6, surface 11 LAH63, surface 13 LAM55, surface 15 PBH53W, surface 16
  LAH53, surface 18 PBH6W, surface 20 PHM52, surface 23 PHM52, surface 25 LAH65, surface 27 FPL53,
  surface 29 LAL59, surface 31 BPH8, surface 32 PHM53, surface 34 521526 (code: index and Abbe
  number), surface 35 FPL53, surface 37 LAM61, surface 40 PBH11W, surface 42 LAH78, surface 44
  LAM61. The indices and Abbe numbers of named glasses are those of the maker's catalog at the d
  line, from the glass files of ZemaxGlass, not from the patent.
- The Zemax file differs from the patent: radius of surface 40: inf here, 1395.66 there; radius of
  surface 35: 57.81 here, 56.43 there; radius of surface 15: 44.15 here, 44.464 there.
- The text prints the radius of surface 45 with the other sign. With the sign used here, which is
  that of the Zemax file, the printed focal lengths follow.
- Field: the text prints this maximum image height.
- Aperture: the text prints f/2.2 for every position.
- The positions are the zoom positions Z1 to Z4 of the patent, focused at infinity (F1). At F2, an
  object distance of 330, d4 is 6.322 and d8 is 14.508. At F3, about 133, they are 7.26 and 24.155.
