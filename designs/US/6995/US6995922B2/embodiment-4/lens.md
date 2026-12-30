# Zoom lens, 8 elements, 5.6611 to 13.0591 mm, f/2.8378 to 4.3575

- lens: US6995922B2/embodiment-4
- source: US6995922B2
- example: Numerical data 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6611 to 13.0591
- f_number: 2.8378 to 4.3575
- half_field_deg: 29.3 to 12.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 8 elements with 6 aspheric surfaces. The focal length is 5.6611 to 13.0591
mm at f/2.8378 to 4.3575, with a half field of 29.3 to 12.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.66108 | 2.8378 | 29.3 | 1.39923 | 6.1984 | 6.1134 | 2.40017 | 0.82209 | 1.19969 |
| 2 | 8.59978 | 3.5255 | 19.1 | 3.84253 | 3.75296 | 3.74403 | 5.01149 | 0.57868 | 1.19992 |
| 3 | 13.05912 | 4.3575 | 12.8 | 6.19793 | 1.39972 | 1.39951 | 6.43661 | 1.49956 | 1.1994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.6796 | 9.02 | 1.58423 / 30.49 | asphere |
| 2 | infinity | 0.165 | air |  |
| 3 | 9.8371 | 2.3 | 1.6935 / 53.21 | asphere |
| 4 | 529.3773 | d4 | air |  |
| 5 | -12.8197 | 0.8 | 1.8061 / 40.92 | asphere |
| 6 | 5.7072 | 0.5 | air | asphere |
| 7 | 8.1113 | 2.1 | 1.84666 / 23.78 |  |
| 8 | 177.2938 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 10.6507 | 4.6389 | 1.6935 / 53.21 | asphere |
| 11 | -9.214 | 0.165 | air | asphere |
| 12 | 9.0658 | 2.09 | 1.58913 / 61.14 |  |
| 13 | 5717.298 | 0.66 | 1.84666 / 23.78 |  |
| 14 | 4.9509 | d14 | air |  |
| 15 | 7.7937 | 2.5 | 1.51742 / 52.43 |  |
| 16 | 22.2524 | d16 | air |  |
| 17 | infinity | 1.32 | 1.51633 / 64.14 | filter or cover glass |
| 18 | infinity | 1.4795 | 1.54771 / 62.84 | filter or cover glass |
| 19 | infinity | 0.33 | air |  |
| 20 | infinity | 0.825 | 1.51633 / 64.14 | filter or cover glass |
| 21 | infinity | d21 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 0 | 5.8448E-04 | -4.7903E-06 | 3.0447E-08 |
| 3 | 0 | 0 | -3.1814E-04 | -2.2382E-06 | 6.3527E-08 |
| 5 | 0 | 0 | -4.1561E-04 | 5.6431E-05 | -2.4336E-07 |
| 6 | 0 | 0 | -1.1787E-03 | 8.4597E-05 | -5.4129E-06 |
| 10 | 0 | 0 | -6.3435E-04 | -1.6391E-05 | -7.1371E-07 |
| 11 | 0 | 0 | 1.9014E-05 | -1.5643E-05 | -2.0218E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.66108 | mm | 0.0226 | printed | zoom data of numerical data 4 in text.md |
| f_2 | focal length | position 2 | 8.59978 | mm | 0.0344 | printed | zoom data of numerical data 4 in text.md |
| f_3 | focal length | position 3 | 13.05912 | mm | 0.0522 | printed | zoom data of numerical data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The table was read by an AI from the text of the patent and traced before it was taken.
