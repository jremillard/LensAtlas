# Zoom lens, 6 elements, 3.333 to 5.6306 mm, f/2.7962 to 4.1024

- lens: US7085072B2/embodiment-12
- source: US7085072B2
- example: Embodiment 12, Numerical Data 12 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 5.6306
- f_number: 2.7962 to 4.1024
- half_field_deg: 38.95 to 20.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 5 aspheric surfaces. The focal length is
3.333 to 5.6306 mm at f/2.7962 to 4.1024, with a half field of 38.95 to 20.5 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d5 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7962 | 38.95 | 0.85 | 2.34353 | 3.03923 | 0.85 | 0.5 |
| 2 | 4.3319 | 3.3153 | 27.5 | 1.82902 | 1.3645 | 2.00769 | 1.88154 | 0.5 |
| 3 | 5.6306 | 4.1024 | 20.5 | 2.28639 | 0.90714 | 0.85 | 3.03923 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.07 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -4.27 | 0.7 | 1.4875 / 70.2 | element 2, asphere |
| 5 | 9.93 | d5 | air |  |
| 6 | 8.01 | 0.79 | 1.7552 / 27.5 | element 3 |
| 7 | 48.23 | 0.25 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 4.77 | 1.89 | 1.4875 / 70.2 | element 4, asphere |
| 10 | -6.73 | 0.1 | air |  |
| 11 | 9.09 | 1.75 | 1.6204 / 60.3 | element 5 |
| 12 | -4.35 | 3.47 | 1.7552 / 27.5 | element 6 |
| 13 | 9.44 | d13 | air | asphere |
| 14 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 15 | infinity | 0.2 | air |  |
| 16 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.7242E-04 | 2.8354E-06 | -1.4378E-07 | 3.2083E-09 |
| 4 | 0 | 1.8964E-03 | -3.5849E-05 | 1.9017E-05 | 0 |
| 7 | 0 | 7.1223E-04 | 1.4077E-04 | -2.3581E-05 | 0 |
| 9 | 0 | -2.2441E-03 | 2.7904E-05 | -3.6935E-06 | 0 |
| 13 | 0 | 3.7428E-03 | 2.65E-04 | -6.5423E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 12, Numerical Data 12 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 12, Numerical Data 12 in text.md |
| f_2 | focal length | position 2 | 4.3319 | mm | 0.0173 | printed | Embodiment 12, Numerical Data 12 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 12, Numerical Data 12 in text.md |
| f_3 | focal length | position 3 | 5.6306 | mm | 0.0225 | printed | Embodiment 12, Numerical Data 12 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 12, Numerical Data 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
