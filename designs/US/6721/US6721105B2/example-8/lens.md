# Zoom lens for a digital camera, 14 elements, 9.2394 to 69.0998 mm, f/2.88 to 4.82

- lens: US6721105B2/example-8
- source: US6721105B2
- example: Example 8, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.2394 to 69.0998
- f_number: 2.88 to 4.82
- half_field_deg: 32.83 to 4.62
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
| 1 | 9.2394 | 2.88 | 32.83 | 1.4 | 17.4652 | 2.567 | 19.0095 |
| 2 | 26.9953 | 4.22 | 11.71 | 11.6216 | 6.6875 | 0.9209 | 31.4212 |
| 3 | 69.0998 | 4.82 | 4.62 | 23.5678 | 2 | 0.5 | 36.66 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.7829 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 34.0803 | 4.75 | 1.69350 / 53.22 | element 2 |
| 3 | -512.6777 | 0.1 | air |  |
| 4 | 32.1059 | 2.8 | 1.49700 / 81.61 | element 3 |
| 5 | 100.1162 | d5 | air |  |
| 6 | 46.3193 | 0.15 | 1.55281 / 37.63 | element 4, asphere |
| 7 | 38.4937 | 0.8 | 1.83481 / 42.72 | element 5 |
| 8 | 9.1197 | 3.55 | air |  |
| 9 | -18.6308 | 0.8 | 1.75500 / 52.32 | element 6 |
| 10 | 48.8492 | 0.1 | air |  |
| 11 | 17.9683 | 3.1 | 1.84666 / 23.78 | element 7 |
| 12 | -24.1829 | 0.55 | air |  |
| 13 | -13.8003 | 0.8 | 1.75500 / 52.32 | element 8 |
| 14 | 69.2346 | d14 | air |  |
| 15 | infinity | 0.5 | air | stop |
| 16 | 14.1059 | 1.85 | 1.60300 / 65.47 | element 9 |
| 17 | 69.0669 | 0.1 | air |  |
| 18 | 14.7657 | 2.25 | 1.49700 / 81.61 | element 10 |
| 19 | 71.8801 | 0.5 | air |  |
| 20 | -38.0948 | 0.8 | 1.76182 / 26.52 | element 11 |
| 21 | 93.0255 | d21 | air |  |
| 22 | 21.6243 | 4 | 1.58913 / 61.18 | element 12, asphere |
| 23 | -20.878 | 0.1 | air |  |
| 24 | 97.7551 | 1 | 1.83400 / 37.17 | element 13 |
| 25 | 15.0158 | 0.7 | air |  |
| 26 | 55.4023 | 2 | 1.48749 / 70.24 | element 14 |
| 27 | -20.3229 | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 5.8871E-06 | -1.3199E-07 | 5.2518E-10 | 2.4739E-11 |
| 22 | -7.853 | -1.3604E-04 | -5.1095E-07 | 1.7308E-09 | 1.0415E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.2394 | mm | 0.037 | printed | Table 8 in text.md |
| f_2 | focal length | position 2 | 26.9953 | mm | 0.108 | printed | Table 8 in text.md |
| f_3 | focal length | position 3 | 69.0998 | mm | 0.2764 | printed | Table 8 in text.md |
| bf_1 | back focal distance | position 1 | 19.0095 | mm | 0.02 | printed | Table 8 in text.md |
| bf_2 | back focal distance | position 2 | 31.4212 | mm | 0.031 | printed | Table 8 in text.md |
| bf_3 | back focal distance | position 3 | 36.66 | mm | 0.037 | printed | Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 20.8780 for the radius of surface 23 without its minus sign. It is negative:
  with it all three printed focal lengths and image distances follow to 0.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
