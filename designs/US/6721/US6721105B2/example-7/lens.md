# Zoom lens for a digital camera, 11 elements, 9.25 to 68.9997 mm, f/2.94 to 4.19

- lens: US6721105B2/example-7
- source: US6721105B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.25 to 68.9997
- f_number: 2.94 to 4.19
- half_field_deg: 34.155 to 4.905
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon for a digital still camera with a small sensor, with four groups of positive,
negative, positive and positive power. 11 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 9.25 | 2.94 | 34.155 | 1.8289 | 27.6563 | 3.0203 | 20.3805 |
| 2 | 26.9999 | 3.69 | 12.37 | 14.2396 | 10.333 | 1.3078 | 29.6301 |
| 3 | 68.9997 | 4.19 | 4.905 | 24.8464 | 1.3 | 0.8819 | 35.2213 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 68.1699 | 1.1 | 1.84666 / 23.78 | element 1 |
| 2 | 36.9502 | 4.15 | 1.75500 / 52.32 | element 2 |
| 3 | 424.3846 | 0.1 | air |  |
| 4 | 30.0615 | 3.45 | 1.49700 / 81.61 | element 3 |
| 5 | 94.3228 | d5 | air |  |
| 6 | 120.6095 | 0.95 | 1.77250 / 49.61 | element 4, asphere |
| 7 | 8.7031 | 4.3 | air |  |
| 8 | -17.703 | 0.8 | 1.75500 / 52.32 | element 5 |
| 9 | 39.6834 | 0.1 | air |  |
| 10 | 22.8115 | 2.45 | 1.84666 / 23.78 | element 6 |
| 11 | -69.6974 | d11 | air |  |
| 12 | infinity | 0.5 | air | stop |
| 13 | 13.6547 | 2.45 | 1.49700 / 81.61 | element 7 |
| 14 | -44.0432 | 0.1 | air |  |
| 15 | 12.9956 | 1.9 | 1.48749 / 70.24 | element 8 |
| 16 | 26.1959 | 2.75 | air |  |
| 17 | -21.9046 | 0.8 | 1.83400 / 37.17 | element 9 |
| 18 | 50 | d18 | air |  |
| 19 | -74.633 | 0.8 | 1.80518 / 25.43 | element 10 |
| 20 | 66.0712 | 0.1 | air |  |
| 21 | 27.883 | 2.95 | 1.56384 / 60.69 | element 11, asphere |
| 22 | -12.4848 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 2.0576E-05 | -2.6745E-07 | 2.1726E-09 | -9.7494E-12 |
| 21 | 2.5003 | -2.503E-04 | 1.1452E-07 | 1.5883E-08 | -4.1833E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.25 | mm | 0.037 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 26.9999 | mm | 0.108 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 68.9997 | mm | 0.276 | printed | Table 7 in text.md |
| bf_1 | back focal distance | position 1 | 20.3805 | mm | 0.02 | printed | Table 7 in text.md |
| bf_2 | back focal distance | position 2 | 29.6301 | mm | 0.03 | printed | Table 7 in text.md |
| bf_3 | back focal distance | position 3 | 35.2213 | mm | 0.035 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 74.6330 for the radius of surface 19 without its minus sign. It is negative:
  with it all three printed focal lengths and image distances follow to 0.001 mm.
- The patent prints 2.0576E-6 for the fourth order term of surface 6. It is 2.0576E-5: only then the
  lens is sharp at the edge of the aperture and over the field at the long end (0.01 instead of 0.08
  mm).
- The table was read by an AI from the text of the patent and traced before it was taken.
