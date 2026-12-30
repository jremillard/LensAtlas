# Zoom lens, 7 elements, 3.333 to 7.3516 mm, f/2.8 to 4.3128

- lens: US7085072B2/embodiment-8
- source: US7085072B2
- example: Embodiment 8, Numerical Data 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 7.3516
- f_number: 2.8 to 4.3128
- half_field_deg: 41.05 to 15.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length is
3.333 to 7.3516 mm at f/2.8 to 4.3128, with a half field of 41.05 to 15.75 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.8 | 41.05 | 1.17677 | 5.62503 | 2.04722 | 0.85 | 0.5 |
| 2 | 4.9499 | 3.4853 | 24.25 | 2.15103 | 2.28536 | 4.39828 | 0.86436 | 0.5 |
| 3 | 7.3516 | 4.3128 | 15.75 | 0.7119 | 0.85 | 7.24757 | 0.88956 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -10.45 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -4.35 | 0.85 | 1.5317 / 48.8 | element 2, asphere |
| 5 | 5.19 | 0.2 | air |  |
| 6 | 7.27 | 1.46 | 1.7552 / 27.5 | element 3 |
| 7 | -18.95 | d7 | air | asphere |
| 8 | infinity | 0 | air | stop |
| 9 | 5.13 | 2.48 | 1.6204 / 60.3 | element 4, asphere |
| 10 | -10.99 | 0.1 | air |  |
| 11 | 7.19 | 1.49 | 1.6204 / 60.3 | element 5 |
| 12 | -6.76 | 0.85 | 1.7552 / 27.5 | element 6 |
| 13 | 5.38 | d13 | air | asphere |
| 14 | -27.68 | 3.12 | 1.6204 / 60.3 | element 7 |
| 15 | -5.66 | d15 | air | asphere |
| 16 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.3347E-04 | -1.3484E-07 | 1.6555E-07 |
| 4 | 0 | 3.0497E-03 | -1.2895E-04 | 3.702E-06 |
| 7 | 0 | 3.4589E-04 | -6.3116E-05 | -2.0139E-06 |
| 9 | 0 | -9.0134E-04 | -3.0104E-05 | 2.6988E-07 |
| 13 | 0 | 3.0206E-03 | 9.5433E-05 | 1.7108E-05 |
| 15 | 0 | 1.5012E-03 | -5.2996E-05 | 1.5048E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 8, Numerical Data 8 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 8, Numerical Data 8 in text.md |
| f_2 | focal length | position 2 | 4.9499 | mm | 0.0198 | printed | Embodiment 8, Numerical Data 8 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 8, Numerical Data 8 in text.md |
| f_3 | focal length | position 3 | 7.3516 | mm | 0.0294 | printed | Embodiment 8, Numerical Data 8 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 8, Numerical Data 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
