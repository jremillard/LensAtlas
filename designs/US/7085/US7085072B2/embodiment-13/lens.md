# Zoom lens, 5 elements, 3.3823 to 6.2138 mm, f/2.7961 to 3.8966

- lens: US7085072B2/embodiment-13
- source: US7085072B2
- example: Embodiment 13, Numerical Data 13 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3823 to 6.2138
- f_number: 2.7961 to 3.8966
- half_field_deg: 39.45 to 19.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 5 elements and 6 aspheric surfaces. The focal length is
3.3823 to 6.2138 mm at f/2.7961 to 3.8966, with a half field of 39.45 to 19.8 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d5 | d9 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3823 | 2.7961 | 39.45 | 6.84942 | 0.88683 | 1.09699 | 0.5 |
| 2 | 4.6042 | 3.4423 | 27.2 | 4.63537 | 0.97827 | 3.24055 | 0.5 |
| 3 | 6.2138 | 3.8966 | 19.8 | 2.38995 | 1.87262 | 4.59993 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.1 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | 364.3 | 4.33 | 1.744 / 44.8 | element 2, asphere |
| 5 | -5.64 | d5 | air | asphere |
| 6 | infinity | 0 | air | stop |
| 7 | 7.09 | 4 | 1.6204 / 60.3 | element 3, asphere |
| 8 | -3.25 | 0.7 | 1.7552 / 27.5 | element 4 |
| 9 | 3.84 | d9 | air | asphere |
| 10 | 9.05 | 1.63 | 1.6204 / 60.3 | element 5 |
| 11 | -7.51 | 0.85 | air | asphere |
| 12 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 13 | infinity | 0.2 | air |  |
| 14 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.0205E-03 | 2.3832E-05 | -1.1154E-06 | 3.7041E-08 |
| 4 | 0 | -2.7833E-03 | -1.424E-04 | -8.5589E-06 | 0 |
| 5 | 0 | -1.8564E-04 | -8.7746E-05 | 5.9383E-06 | 0 |
| 7 | 0 | 1.0193E-03 | -5.2543E-05 | 6.9508E-06 | 0 |
| 9 | 0 | 1.7133E-03 | -9.2876E-05 | -3.4357E-05 | 0 |
| 11 | 0 | -6.5926E-04 | 5.258E-06 | 3.3478E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3823 | mm | 0.0135 | printed | Embodiment 13, Numerical Data 13 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 13, Numerical Data 13 in text.md |
| f_2 | focal length | position 2 | 4.6042 | mm | 0.0184 | printed | Embodiment 13, Numerical Data 13 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 13, Numerical Data 13 in text.md |
| f_3 | focal length | position 3 | 6.2138 | mm | 0.0249 | printed | Embodiment 13, Numerical Data 13 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 13, Numerical Data 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The thickness of surface 1 is printed as -3.50, the direction in front of the mirror; 3.50 is
  used, as for the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
