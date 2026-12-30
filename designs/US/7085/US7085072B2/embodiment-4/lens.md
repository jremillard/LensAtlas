# Zoom lens, 6 elements, 3.333 to 7.0274 mm, f/2.7973 to 3.7767

- lens: US7085072B2/embodiment-4
- source: US7085072B2
- example: Embodiment 4, Numerical Data 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 7.0274
- f_number: 2.7973 to 3.7767
- half_field_deg: 43.9 to 16.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length is
3.333 to 7.0274 mm at f/2.7973 to 3.7767, with a half field of 43.9 to 16.85 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d6 | d12 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7973 | 43.9 | 0.85 | 5.8291 | 4.63987 | 0.5 |
| 2 | 4.8301 | 3.2368 | 25.8 | 1.95549 | 2.49387 | 6.8696 | 0.5 |
| 3 | 7.0274 | 3.7767 | 16.85 | 0.90306 | 0.85 | 9.5659 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.98 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -6.43 | 0.91 | 1.6385 / 55.4 | element 2, asphere |
| 5 | 4.66 | 1.28 | 1.7552 / 27.5 | element 3 |
| 6 | 48.99 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 4.74 | 4.72 | 1.6204 / 60.3 | element 4, asphere |
| 9 | -4.88 | 0.7 | 1.7552 / 27.5 | element 5 |
| 10 | 41.78 | 1.06 | air | asphere |
| 11 | 4.94 | 1.21 | 1.6204 / 60.3 | element 6 |
| 12 | 30.37 | d12 | air | asphere |
| 13 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 3.2903E-04 | -9.6581E-07 | 3.0034E-08 | 2.9458E-09 |
| 4 | 0 | 3.1382E-04 | 5.7936E-05 | -7.3133E-06 | 0 |
| 6 | 0 | 5.1928E-04 | 4.521E-05 | -4.8022E-06 | 0 |
| 8 | 0 | -4.5913E-04 | -8.3395E-06 | 1.4671E-06 | 0 |
| 10 | 0 | 7.391E-04 | 1.3508E-06 | 9.9062E-06 | 0 |
| 12 | 0 | 2.3409E-03 | 2.3116E-05 | -2.0528E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 4, Numerical Data 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 4, Numerical Data 4 in text.md |
| f_2 | focal length | position 2 | 4.8301 | mm | 0.0193 | printed | Embodiment 4, Numerical Data 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 4, Numerical Data 4 in text.md |
| f_3 | focal length | position 3 | 7.0274 | mm | 0.0281 | printed | Embodiment 4, Numerical Data 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 4, Numerical Data 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
