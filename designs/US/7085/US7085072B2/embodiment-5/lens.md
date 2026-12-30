# Zoom lens, 6 elements, 3.333 to 6.5574 mm, f/2.8 to 3.4701

- lens: US7085072B2/embodiment-5
- source: US7085072B2
- example: Embodiment 5, Numerical Data 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 6.5574
- f_number: 2.8 to 3.4701
- half_field_deg: 43.65 to 18.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length is
3.333 to 6.5574 mm at f/2.8 to 3.4701, with a half field of 43.65 to 18.25 degrees. The table gives
3 positions.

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
| 1 | 3.333 | 2.8 | 43.65 | 0.95034 | 5.86637 | 5.00517 | 0.5 |
| 2 | 4.6752 | 3.1177 | 26.9 | 1.99811 | 2.48455 | 7.33922 | 0.5 |
| 3 | 6.5574 | 3.4701 | 18.25 | 0.96841 | 0.85 | 10.00347 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.48 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -6.24 | 0.7 | 1.4875 / 70.2 | element 2, asphere |
| 5 | 4.48 | 1.22 | 1.7552 / 27.5 | element 3 |
| 6 | 12.64 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 5.46 | 5.43 | 1.6385 / 55.4 | element 4, asphere |
| 9 | -4.32 | 0.7 | 1.7552 / 27.5 | element 5 |
| 10 | -133.95 | 1.66 | air | asphere |
| 11 | 8.88 | 1.72 | 1.4875 / 70.2 | element 6 |
| 12 | -10.25 | d12 | air | asphere |
| 13 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.8839E-04 | 6.1279E-07 | -8.9392E-09 | 2.5293E-09 |
| 4 | 0 | -7.867E-04 | 1.2664E-04 | -8.0838E-06 | 0 |
| 6 | 0 | 2.6892E-04 | 1.0456E-04 | -6.2492E-06 | 0 |
| 8 | 0 | -2.688E-04 | 1.3308E-05 | -1.5466E-07 | 0 |
| 10 | 0 | 1.6666E-03 | 3.0893E-05 | 3.5494E-06 | 0 |
| 12 | 0 | -1.4223E-04 | 3.5655E-06 | -3.0753E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 5, Numerical Data 5 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 5, Numerical Data 5 in text.md |
| f_2 | focal length | position 2 | 4.6752 | mm | 0.0187 | printed | Embodiment 5, Numerical Data 5 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 5, Numerical Data 5 in text.md |
| f_3 | focal length | position 3 | 6.5574 | mm | 0.0262 | printed | Embodiment 5, Numerical Data 5 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 5, Numerical Data 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
