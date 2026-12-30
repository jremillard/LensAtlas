# Zoom projection lens, 15 elements, 30.3 to 54.69 mm, f/2 to 2.07

- lens: US7826147B2/embodiment-2
- source: US7826147B2
- example: Table 2 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 30.3 to 54.69
- f_number: 2 to 2.07
- half_field_deg: 23.4 to 13.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 15 elements and 2 aspheric surfaces. The focal length is 30.3 to 54.69 mm at f/2 to 2.07,
with a half field of 23.4 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d10 | d12 | d14 | d19 | d27 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 30.3 | 3000 | 2 | 23.4 | 24.499 | 15.3 | 27.184 | 17.017 | 7.504 | 12.279 |
| 2 | 42.47 | 3000 | not given | not given | 23.594 | 39.11 | 3.853 | 7.348 | 17.599 | 12.279 |
| 3 | 54.69 | 3000 | 2.07 | 13.5 | 0.1 | 56.672 | 1.54 | 1.446 | 31.746 | 12.279 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.71396 | 5 | 1.84666 / 23.78 | element 1 |
| 2 | 27.24947 | 9.903 | air |  |
| 3 | 47.95901 | 5 | 1.84666 / 23.78 | element 2 |
| 4 | 36.76322 | 5.853 | air |  |
| 5 | 154.57588 | 3.2 | 1.52996 / 55.8 | element 3, asphere |
| 6 | 46.9676 | 12.113 | air | asphere |
| 7 | -29.52063 | 4.078 | 1.48749 / 70.24 | element 4 |
| 8 | -45.65684 | 0.1 | air |  |
| 9 | 802.59611 | 6.557 | 1.834 / 37.16 | element 5 |
| 10 | -71.32216 | d10 | air |  |
| 11 | 76.3778 | 6.082 | 1.7859 / 44.2 | element 6 |
| 12 | -13593.54213 | d12 | air |  |
| 13 | -184.14534 | 2 | 1.744 / 44.79 | element 7 |
| 14 | 73.89113 | d14 | air |  |
| 15 | infinity | 0.1 | air | stop |
| 16 | 86.03465 | 2 | 1.801 / 34.97 | element 8 |
| 17 | 25.50964 | 6.788 | 1.84666 / 23.78 | element 9 |
| 18 | 851.08817 | 4.403 | air |  |
| 19 | infinity | d19 | air |  |
| 20 | -75.66415 | 2 | 1.80518 / 25.43 | element 10 |
| 21 | 39.0173 | 8.191 | 1.603 / 65.44 | element 11 |
| 22 | -41.19494 | 2.553 | air |  |
| 23 | -30.85771 | 2 | 1.68893 / 31.08 | element 12 |
| 24 | 97.10162 | 7.373 | 1.48749 / 70.24 | element 13 |
| 25 | -48.56306 | 0.1 | air |  |
| 26 | 166.33508 | 8.214 | 1.497 / 81.55 | element 14 |
| 27 | -45.42346 | d27 | air |  |
| 28 | 80.58398 | 4.888 | 1.84666 / 23.78 | element 15 |
| 29 | 1509.76105 | 2.5 | air |  |
| 30 | infinity | 43 | 1.5168 / 64.17 | glass block or cover glass |
| 31 | infinity | 5 | air |  |
| 32 | infinity | 23 | 1.80518 / 25.43 | glass block or cover glass |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 7.46882E-06 | -1.12872E-08 | 5.00633E-11 | -8.91599E-14 | 8.60078E-17 |
| 6 | 0 | 1.27945E-06 | -1.51452E-08 | 5.04442E-11 | -9.98777E-14 | 9.16003E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.3 | mm | 0.121 | printed | Table 2 in text.md |
| bf_1 | paraxial image distance from the last surface | position 1 | 12.279 | mm | 0.1818 | printed | Table 2 in text.md |
| bf_2 | paraxial image distance from the last surface | position 2 | 12.279 | mm | 0.2548183995 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 54.69 | mm | 0.219 | printed | Table 2 in text.md |
| bf_3 | paraxial image distance from the last surface | position 3 | 12.279 | mm | 0.32814 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is not printed. Used is 3 m: at this distance the image of all zoom positions
  of embodiments 2 and 3 lies at the printed place, to 0.02 mm.
- The table of spaces names d13, but the moving space is behind surface 12: the lens table prints
  15.300 there, the value of the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
