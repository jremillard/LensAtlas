# Zoom lens, 6 elements, 3.333 to 6.0963 mm, f/2.7978 to 3.8098

- lens: US7085072B2/embodiment-9
- source: US7085072B2
- example: Embodiment 9, Numerical Data 9 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 6.0963
- f_number: 2.7978 to 3.8098
- half_field_deg: 41.6 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length is
3.333 to 6.0963 mm at f/2.7978 to 3.8098, with a half field of 41.6 to 19.8 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d7 | d11 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7978 | 41.6 | 0.85 | 5.68455 | 2.66687 | 0.5 |
| 2 | 4.5076 | 3.28 | 27.75 | 1.85271 | 2.37694 | 4.97177 | 0.5 |
| 3 | 6.0963 | 3.8098 | 19.8 | 0.85 | 0.85 | 7.50142 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.24 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -6.42 | 0.7 | 1.5481 / 45.8 | element 2, asphere |
| 5 | 4.88 | 0.66 | air |  |
| 6 | 6.35 | 3.46 | 1.7552 / 27.5 | element 3 |
| 7 | -197.62 | d7 | air | asphere |
| 8 | infinity | 0 | air | stop |
| 9 | 4.66 | 5.5 | 1.6204 / 60.3 | element 4, asphere |
| 10 | -3.8 | 0.7 | 1.7552 / 27.5 | element 5 |
| 11 | -28.86 | d11 | air | asphere |
| 12 | 14.14 | 2.31 | 1.4875 / 70.2 | element 6 |
| 13 | -18.38 | 1.72 | air | asphere |
| 14 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.1925E-04 | -8.6387E-06 | 1.9647E-07 | -1.1057E-09 |
| 4 | 0 | 1.3671E-03 | 8.1771E-05 | -3.6217E-06 | 0 |
| 7 | 0 | 4.3065E-04 | 2.6013E-05 | -2.0824E-06 | 0 |
| 9 | 0 | -4.1184E-04 | 1.1206E-05 | -4.1289E-07 | 0 |
| 11 | 0 | 2.1294E-03 | 8.6703E-05 | 1.0081E-05 | 0 |
| 13 | 0 | -6.2678E-04 | -3.8823E-05 | 1.137E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 9, Numerical Data 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 9, Numerical Data 9 in text.md |
| f_2 | focal length | position 2 | 4.5076 | mm | 0.018 | printed | Embodiment 9, Numerical Data 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 9, Numerical Data 9 in text.md |
| f_3 | focal length | position 3 | 6.0963 | mm | 0.0244 | printed | Embodiment 9, Numerical Data 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 9, Numerical Data 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
