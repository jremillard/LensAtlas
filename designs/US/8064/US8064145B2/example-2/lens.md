# Telephoto zoom lens, 20 elements, 72.5 to 290.9 mm, f/4.66 to f/5.87, diffractive

- lens: US8064145B2/example-2
- source: US8064145B2
- example: Numerical Example 2, in text.md
- type: zoom lens
- elements: 20
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.5 to 290.9
- f_number: 4.66 to 5.87
- half_field_deg: 16.615 to 4.255
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto zoom lens by Canon from the patent "Optical system and optical apparatus using the
same". It has 20 elements. A diffractive face and one very dispersive thin element correct the color
errors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d16 | d19 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.5 | 4.66 | 16.615 | 1.3 | 13.58 | 3.5 | 5.97 | 11.14 | 10.29 |
| 2 | 135.5 | 4.97 | 9.07 | 26.62 | 1.88 | 11.7 | 4.07 | 12.26 | 13.7 |
| 3 | 290.9 | 5.87 | 4.255 | 58.14 | 1.2 | 18.97 | 1.6 | 1.2 | 27.68 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.037 | 4.78 | 1.56384 / 60.7 | element 1 |
| 2 | -737.878 | 0.15 | air |  |
| 3 | 61.535 | 1.5 | 2.00330 / 28.3 | element 2 |
| 4 | 49.753 | 7.83 | 1.48749 / 70.2 | element 3 |
| 5 | 323.186 | 1.5 | 1.57160 / 13.5 | element 4, asphere |
| 6 | 218.303 | d6 | air |  |
| 7 | infinity | 1.48 | air |  |
| 8 | -139.062 | 1.5 | 1.60300 / 65.4 | element 5 |
| 9 | 34.828 | 2.64 | air |  |
| 10 | -44.236 | 1.5 | 1.69350 / 53.2 | element 6 |
| 11 | 35.876 | 2.69 | 2.00330 / 28.3 | element 7 |
| 12 | 293.553 | d12 | air |  |
| 13 | 38.281 | 1.5 | 1.92286 / 18.9 | element 8 |
| 14 | 27.99 | 4.99 | 1.48749 / 70.2 | element 9 |
| 15 | -32.739 | 1 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | -20.841 | 1.5 | 1.51633 / 64.1 | element 10 |
| 18 | 27.706 | 3.46 | 1.69895 / 30.1 | element 11 |
| 19 | -604.437 | d19 | air |  |
| 20 | -128.523 | 3.67 | 1.51633 / 64.1 | element 12 |
| 21 | -23.268 | 0.15 | air |  |
| 22 | 97.878 | 5.01 | 1.53996 / 59.5 | element 13 |
| 23 | -19.708 | 1.5 | 2.00330 / 28.3 | element 14 |
| 24 | -57.813 | 0.15 | air |  |
| 25 | 67.9 | 3.42 | 1.60300 / 65.4 | element 15 |
| 26 | -57.227 | d26 | air |  |
| 27 | 82.443 | 1.5 | 1.88300 / 40.8 | element 16 |
| 28 | 23.592 | 2.29 | air |  |
| 29 | -1759.7 | 3.21 | 1.84666 / 23.8 | element 17 |
| 30 | -27.495 | 1.5 | 1.88300 / 40.8 | element 18 |
| 31 | 88.25 | d31 | air |  |
| 32 | 44.586 | 3.36 | 1.64769 / 33.8 | element 19 |
| 33 | 83.922 | 1.5 | 1.48749 / 70.2 | diffractive, element 20, diffractive |
| 34 | 88.009 | 40.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -2.01028 | 2.30792E-08 | -6.52447E-11 | 3.69853E-14 |
| 15 | -1.42357 | 2.1216E-06 | -3.94118E-09 | 1.37187E-11 |

| surface | C2 | C4 | C6 |
|---|---|---|---|
| 33 | -4.56068E-05 | 4.59548E-08 | -2.54253E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.5 | mm | 0.29 | printed | lens table of Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 135.5 | mm | 0.542 | printed | lens table of Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 290.9 | mm | 1.16 | printed | lens table of Numerical Example 2 in text.md |
| bf | paraxial focus from the last surface of the table | position 1 | 40.04 | mm | 0.2 | printed | lens table of Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The phase terms C1, C2, C3 of the patent are C2, C4, C6 here. They count as an added optical path
  in mm: with that sign the printed focal lengths follow.
- The aspheric values are headed "6-th" and "16-th surface", but the stars in the lens table stand
  at surfaces 5 and 15, and surface 16 is the stop. They belong to 5 and 15.
- The table was read by an AI from the text of the patent and traced before it was taken.
