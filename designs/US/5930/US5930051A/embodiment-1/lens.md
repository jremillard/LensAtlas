# Zoom lens, 17 elements, 29 to 102 mm, f/3.6

- lens: US5930051A/embodiment-1
- source: US5930051A
- example: Embodiment 1, TABLE 1 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 102
- f_number: 3.6
- half_field_deg: 38.1 to 11.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system for inner focusing". It has 17
elements and 2 aspheric surfaces. The focal length is 29 to 102 mm at f/3.6, with a half field of
38.1 to 11.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K; here K is the usual conic constant.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d18 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 29 | 3.6 | 38.1 | 1.15591 | 21.87071 | 11.97487 | 37.99217 |
| 2 | 50 | 3.6 | not given | 21.97167 | 9.69582 | 3.334 | 61.34587 |
| 3 | 102 | 3.6 | 11.6 | 52.3214 | 0.86248 | 4.98721 | 88.37687 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 209.1994 | 2 | 1.804581 / 25.5 | element 1 |
| 2 | 123.3916 | 8 | 1.49782 / 82.52 | element 2 |
| 3 | -344.5143 | 0.1 | air |  |
| 4 | 56.5074 | 5.4 | 1.49782 / 82.52 | element 3 |
| 5 | 93.2641 | d5 | air |  |
| 6 | 109.125 | 1.7 | 1.772789 / 49.45 | element 4 |
| 7 | 15.6692 | 10.6649 | air | asphere |
| 8 | 60.4809 | 7 | 1.74 / 28.19 | element 5 |
| 9 | -25.6142 | 1.4 | 1.772789 / 49.45 | element 6 |
| 10 | 115.3664 | 4.5 | air |  |
| 11 | -26.1284 | 2 | 1.772789 / 49.45 | element 7, asphere |
| 12 | -37.389 | d12 | air |  |
| 13 | infinity | 2.5 | air | stop |
| 14 | -1254.9023 | 4.5 | 1.51823 / 58.9 | element 8 |
| 15 | -47.1898 | 0.1 | air |  |
| 16 | 62.0105 | 10 | 1.58913 / 61.09 | element 9 |
| 17 | -30.895 | 2 | 1.79504 / 28.56 | element 10 |
| 18 | -89.4354 | d18 | air |  |
| 19 | 47.1402 | 5 | 1.51823 / 58.9 | element 11 |
| 20 | 716.9156 | 1 | air |  |
| 21 | 132.5979 | 4.5 | 1.5168 / 64.1 | element 12 |
| 22 | -106.3722 | 1.6 | 1.796681 / 45.37 | element 13 |
| 23 | 59.7794 | 10 | air |  |
| 24 | 443.3049 | 1.7 | 1.834 / 37.2 | element 14 |
| 25 | 39.5548 | 9 | 1.531721 / 48.97 | element 15 |
| 26 | -38.1373 | 0.1 | air |  |
| 27 | 74.7573 | 5 | 1.5168 / 64.1 | element 16 |
| 28 | -164.5801 | 3.2 | air |  |
| 29 | -37.2162 | 2 | 1.772789 / 49.45 | element 17 |
| 30 | -82.4474 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.0766 | -6.9203E-06 | -7.9442E-09 | -8.6125E-11 | 5.5437E-15 |
| 11 | -0.7361 | 1.5919E-06 | 1.2072E-08 | 4.2592E-11 | 7.4253E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | Embodiment 1, TABLE 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37.99217 | mm | 0.174 | printed | Embodiment 1, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1, TABLE 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 61.34587 | mm | 0.3 | printed | Embodiment 1, TABLE 1 in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 1, TABLE 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 88.37687 | mm | 0.612 | printed | Embodiment 1, TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
