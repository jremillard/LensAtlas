# Zoom lens, 13 elements, 38.9916 to 184.2739 mm, f/3.96 to 11

- lens: US5781348A/embodiment-8
- source: US5781348A
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 38.9916 to 184.2739
- f_number: 3.96 to 11
- half_field_deg: 29.26 to 6.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 38.9916 to 184.2739 mm at f/3.96 to 11, with a half field of
29.26 to 6.54 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.9916 | 3.96 | 29.26 | 2.1456 | 5.0942 | 2.4786 | 17.6699 | 8.2242 |
| 2 | 71.3347 | 5.95 | 16.27 | 13.1825 | 3.4256 | 4.1472 | 10.7902 | 25.6272 |
| 3 | 121.5085 | 8.34 | 9.78 | 23.1413 | 2.2828 | 5.29 | 5.7074 | 48.2883 |
| 4 | 184.2739 | 11 | 6.54 | 29.6264 | 1.8932 | 5.6796 | 1.8932 | 75.6604 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.8786 | 4.039 | 1.48749 / 70.41 | element 1 |
| 2 | -44.0268 | 1.389 | 1.84666 / 23.83 | element 2 |
| 3 | -71.2983 | d3 | air |  |
| 4 | -47.9671 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 23.321 | 1.01 | air |  |
| 6 | 18.5288 | 2.903 | 1.80518 / 25.46 | element 4 |
| 7 | -82.6139 | 0.694 | air |  |
| 8 | -22.7213 | 1.01 | 1.835 / 42.97 | element 5 |
| 9 | 134.9364 | d9 | air |  |
| 10 | 1262.136 | 2.146 | 1.5168 / 64.2 | element 6 |
| 11 | -20.0833 | d11 | air |  |
| 12 | infinity | 2.272 | air | stop |
| 13 | -40.8344 | 1.262 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.1068 | 0.884 | air |  |
| 15 | 29.3204 | 3.155 | 1.48749 / 70.41 | element 8 |
| 16 | -14.5314 | 1.01 | 1.84666 / 23.83 | element 9 |
| 17 | -23.7048 | 1.767 | air |  |
| 18 | -34.812 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -26.1669 | d19 | air |  |
| 20 | -92.0506 | 3.282 | 1.84666 / 23.83 | element 11 |
| 21 | -24.0797 | 0.126 | air |  |
| 22 | -51.8483 | 1.262 | 1.835 / 42.97 | element 12 |
| 23 | 527.5741 | 5.049 | air |  |
| 24 | -14.9064 | 1.515 | 1.835 / 42.97 | element 13 |
| 25 | -125.8215 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.6928 | -2.19013E-05 | -9.86635E-09 | -2.20304E-09 | 2.30576E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9916 | mm | 0.156 | printed | Embodiment 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.2242 | mm | 0.2339496 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 71.3347 | mm | 0.285 | printed | Embodiment 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 25.6272 | mm | 0.4280082 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 121.5085 | mm | 0.486 | printed | Embodiment 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 48.2883 | mm | 0.729051 | printed | Embodiment 8 in text.md |
| f_4 | focal length | position 4 | 184.2739 | mm | 0.737 | printed | Embodiment 8 in text.md |
| bf_4 | paraxial focus from the last surface | position 4 | 75.6604 | mm | 1.1056434 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the table prints 22.321 for radius 5. With 23.321 the second group has its printed focal
  length -23.224, and the four focal lengths and image distances come out as printed (within 0.01
  %).
- Misprint: the second value of space 3 is printed 1.1825; a digit is lost. With 13.1825 focal
  length and image distance of this position come out as printed.
- Misprint: the coefficient C_10 is printed -2.30576 x 10^-11. With the plus sign the light meets in
  one point at all four positions; with the minus sign it misses by several millimetres at long
  focal lengths. Examples 4 to 7 have a plus sign too.
- The table was read by an AI from the text of the patent and traced before it was taken.
