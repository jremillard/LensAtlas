# Zoom lens, 6 elements, 3.333 to 5.6108 mm, f/2.7966 to 3.6229

- lens: US7085072B2/embodiment-3
- source: US7085072B2
- example: Embodiment 3, Numerical Data 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 5.6108
- f_number: 2.7966 to 3.6229
- half_field_deg: 37.7 to 19.85
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 6 aspheric surfaces. The focal length is
3.333 to 5.6108 mm at f/2.7966 to 3.6229, with a half field of 37.7 to 19.85 degrees. The table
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d7 | d10 | d14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7966 | 37.7 | 0.85 | 5.93345 | 1.6733 | 3.15718 | 0.5 |
| 2 | 4.3051 | 3.1175 | 26.3 | 3.9141 | 2.86935 | 0.96399 | 3.86649 | 0.5 |
| 3 | 5.6108 | 3.6229 | 19.85 | 5.93345 | 0.85 | 0 | 4.83048 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.31 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 4 | 1.8061 / 40.9 | element 2 |
| 3 | -9.81 | d3 | air | asphere |
| 4 | -5.1 | 0.7 | 1.623 / 58.2 | element 3, asphere |
| 5 | 4.08 | 1.59 | 1.744 / 44.8 | element 4 |
| 6 | -49.37 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 3.72 | 4.2 | 1.6204 / 60.3 | element 5, asphere |
| 9 | -3.5 | 1.62 | 1.7552 / 27.5 | element 6 |
| 10 | -24.79 | d10 | air | asphere |
| 11 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5899E-03 | -6.1847E-06 | 3.3333E-08 | 6.2797E-09 |
| 3 | 0 | 4.761E-04 | 2.4854E-06 | -8.9182E-08 | 0 |
| 4 | 0 | 1.5951E-03 | 7.7248E-05 | -7.6218E-07 | 0 |
| 6 | 0 | 9.6206E-04 | 6.2865E-05 | -7.8818E-07 | 0 |
| 8 | 0 | -9.5143E-04 | 3.9724E-05 | -7.0827E-06 | 0 |
| 10 | 0 | 4.7104E-03 | 2.2455E-04 | 7.5432E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 3, Numerical Data 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 3, Numerical Data 3 in text.md |
| f_2 | focal length | position 2 | 4.3051 | mm | 0.0172 | printed | Embodiment 3, Numerical Data 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 3, Numerical Data 3 in text.md |
| f_3 | focal length | position 3 | 5.6108 | mm | 0.0224 | printed | Embodiment 3, Numerical Data 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 3, Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
