# Zoom lens for a digital camera, 14 elements, 9.24 to 69.0818 mm, f/2.88 to 4.57

- lens: US6721105B2/example-6
- source: US6721105B2
- example: Example 6, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.24 to 69.0818
- f_number: 2.88 to 4.57
- half_field_deg: 32.84 to 4.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a digital still camera with a small sensor, with four groups of positive,
negative, positive and positive power. 14 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d21 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 9.24 | 2.88 | 32.84 | 1.664 | 14.9508 | 4.1931 | 19.0092 |
| 2 | 27.8466 | 4.07 | 11.365 | 12.6396 | 5.2294 | 1.137 | 31.8223 |
| 3 | 69.0818 | 4.57 | 4.62 | 23.3546 | 1.2 | 0.5 | 36.5596 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.1774 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 32.3102 | 4.85 | 1.69350 / 53.22 | element 2 |
| 3 | -1100.307 | 0.1 | air |  |
| 4 | 31.3882 | 3 | 1.49700 / 81.61 | element 3 |
| 5 | 101.4717 | d5 | air |  |
| 6 | 49.8292 | 0.15 | 1.55281 / 37.63 | element 4, asphere |
| 7 | 40.9329 | 0.8 | 1.83481 / 42.72 | element 5 |
| 8 | 8.7597 | 3.3 | air |  |
| 9 | -17.9739 | 0.8 | 1.75500 / 52.32 | element 6 |
| 10 | 38.2993 | 0.1 | air |  |
| 11 | 16.0444 | 3 | 1.84666 / 23.78 | element 7 |
| 12 | -23.2486 | 0.5 | air |  |
| 13 | -13.2328 | 0.8 | 1.75500 / 52.32 | element 8 |
| 14 | 49.6952 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 18.1909 | 1.9 | 1.60300 / 65.47 | element 9 |
| 17 | -51.1289 | 0.1 | air |  |
| 18 | 14.6261 | 1.75 | 1.49700 / 81.61 | element 10 |
| 19 | 68.3896 | 0.45 | air |  |
| 20 | -36.0893 | 0.8 | 1.76182 / 26.52 | element 11 |
| 21 | 69.301 | d21 | air |  |
| 22 | 106.1688 | 1.75 | 1.58913 / 61.18 | element 12, asphere |
| 23 | -21.4784 | 2 | air |  |
| 24 | -106.255 | 0.8 | 1.83400 / 37.17 | element 13 |
| 25 | 23.9421 | 0.5 | air |  |
| 26 | 51.6969 | 2.75 | 1.48749 / 70.24 | element 14 |
| 27 | -11.8754 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 4.7617E-06 | -4.6171E-07 | 1.1942E-08 | -5.6946E-11 |
| 22 | 9.9633 | -2.1372E-04 | 9.9701E-08 | 3.6294E-09 | -5.3913E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.24 | mm | 0.037 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 27.8466 | mm | 0.1114 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 69.0818 | mm | 0.2763 | printed | Table 6 in text.md |
| bf_1 | back focal distance | position 1 | 19.0092 | mm | 0.02 | printed | Table 6 in text.md |
| bf_2 | back focal distance | position 2 | 31.8223 | mm | 0.032 | printed | Table 6 in text.md |
| bf_3 | back focal distance | position 3 | 36.5596 | mm | 0.037 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints +2.1372E-4 for the fourth order term of surface 22. It is negative: as printed
  the edge of the lens misses the focus by up to 2.8 mm, with the minus sign by less than 0.05 mm.
  Examples 7 and 8 have a negative term there too.
- The table was read by an AI from the text of the patent and traced before it was taken.
