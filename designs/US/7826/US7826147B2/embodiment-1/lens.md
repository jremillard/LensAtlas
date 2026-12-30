# Zoom projection lens, 15 elements, 30.3 to 54.7 mm, f/2 to 2.1

- lens: US7826147B2/embodiment-1
- source: US7826147B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.3 to 54.7
- f_number: 2 to 2.1
- half_field_deg: 23.4 to 13.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 15 elements and 2 aspheric surfaces. The focal length is 30.3 to 54.7 mm at f/2 to 2.1, with
a half field of 23.4 degrees at the wide end. The last block of glass stands for the prism and the
cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d10 | d12 | d14 | d18 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.3 | 3000 | 2 | 23.4 | 57.339 | 0.5 | 4.755 | 28.95 | 1.323 | 13.385 |
| 2 | 42.397 | 3000 | not given | not given | 12.704 | 18.429 | 29.625 | 17.627 | 14.482 | 13.385 |
| 3 | 54.7 | 3000 | 2.1 | 13.5 | 0.753 | 0.89 | 43.494 | 14.588 | 33.142 | 13.385 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.06989 | 5 | 1.84666 / 23.78 | element 1 |
| 2 | 24.48506 | 9.631 | air |  |
| 3 | 34.89594 | 5 | 1.84666 / 23.78 | element 2 |
| 4 | 28.94599 | 5.992 | air |  |
| 5 | 152.84434 | 3.2 | 1.52996 / 55.8 | element 3, asphere |
| 6 | 40.31055 | 10.852 | air | asphere |
| 7 | -26.46739 | 5 | 1.51633 / 64.14 | element 4 |
| 8 | -45.69863 | 0.479 | air |  |
| 9 | -636.65633 | 6.49 | 1.834 / 37.16 | element 5 |
| 10 | -57.00065 | d10 | air |  |
| 11 | 127.68378 | 3.639 | 1.48749 / 70.24 | element 6 |
| 12 | 453.24993 | d12 | air |  |
| 13 | 88.12788 | 5.618 | 1.7432 / 49.34 | element 7 |
| 14 | -1237.15164 | d14 | air |  |
| 15 | -126.98282 | 2 | 1.72047 / 34.71 | element 8 |
| 16 | 35.16 | 6.339 | 1.84666 / 23.78 | element 9 |
| 17 | 722.84072 | 2.728 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | -1295.15805 | 2 | 1.76182 / 26.52 | element 10 |
| 20 | 32.41414 | 9.192 | 1.48749 / 70.24 | element 11 |
| 21 | -37.51828 | 1.722 | air |  |
| 22 | -30.48106 | 2 | 1.7495 / 35.28 | element 12 |
| 23 | 69.30141 | 6.269 | 1.48749 / 70.24 | element 13 |
| 24 | -76.76585 | 0.1 | air |  |
| 25 | 127.59388 | 8.856 | 1.497 / 81.55 | element 14 |
| 26 | -39.26627 | d26 | air |  |
| 27 | 85.90838 | 5.027 | 1.84666 / 23.78 | element 15 |
| 28 | -12212.30429 | 2.5 | air |  |
| 29 | infinity | 43 | 1.5168 / 64.17 | glass block or cover glass |
| 30 | infinity | 5 | air |  |
| 31 | infinity | 23 | 1.80518 / 25.43 | glass block or cover glass |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 6.21678E-06 | -5.59737E-09 | 6.6858E-11 | -1.72601E-13 | 2.49518E-16 |
| 6 | 0 | -3.42988E-06 | -1.05626E-08 | 5.2907E-11 | -1.56271E-13 | 1.96587E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.3 | mm | 0.121 | printed | Table 1 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 13.385 | mm | 0.1818 | printed | Table 1 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 13.385 | mm | 0.2543797058 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 54.7 | mm | 0.219 | printed | Table 1 in text.md |
| bf_3 | paraxial image distance from the last surface | position 3 | 13.385 | mm | 0.3282 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. Used is 3 m: at this distance the image of all zoom positions
  of embodiments 2 and 3 lies at the printed place, to 0.02 mm.
- Surface 16: the patent prints a plane, used is a radius of 35.16. With a plane the image lies 15
  mm behind the printed place and the picture is not sharp. With 35.16 the image lies at the printed
  place at all three positions and the rays are ten times sharper; the same cemented surface in
  embodiments 2 and 3 has radii of 25.5 and 33.9. The value was calculated, its last digit is
  uncertain.
- The table was read by an AI from the text of the patent and traced before it was taken.
