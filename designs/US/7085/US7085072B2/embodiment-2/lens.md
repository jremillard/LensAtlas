# Zoom lens, 6 elements, 3.333 to 5.7504 mm, f/2.7957 to 3.7269

- lens: US7085072B2/embodiment-2
- source: US7085072B2
- example: Embodiment 2, Numerical Data 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 5.7504
- f_number: 2.7957 to 3.7269
- half_field_deg: 38.95 to 20
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 5 aspheric surfaces. The focal length is
3.333 to 5.7504 mm at f/2.7957 to 3.7269, with a half field of 38.95 to 20 degrees. The table gives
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

| position | focal length | F-number | half field (deg) | d3 | d6 | d10 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.7957 | 38.95 | 0.85 | 6.61252 | 3.86484 | 0.5 |
| 2 | 4.4012 | 3.2262 | 26.6 | 3.37989 | 2.8688 | 5.07867 | 0.5 |
| 3 | 5.7504 | 3.7269 | 20 | 3.98927 | 0.85 | 6.4881 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.75 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | element 2 |
| 3 | -43.68 | d3 | air |  |
| 4 | 59.08 | 0.86 | 1.5673 / 42.8 | element 3, asphere |
| 5 | 3.31 | 1.48 | 1.7552 / 27.5 | element 4 |
| 6 | 6.77 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.45 | 4.12 | 1.6204 / 60.3 | element 5, asphere |
| 9 | -3.22 | 0.7 | 1.7552 / 27.5 | element 6 |
| 10 | -20.75 | d10 | air | asphere |
| 11 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 12 | infinity | 0.2 | air |  |
| 13 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.5585E-03 | -2.0366E-05 | 7.5634E-07 | -1.2964E-08 |
| 4 | 0 | -3.9315E-03 | 2.2333E-06 | 1.0373E-05 | 0 |
| 6 | 0 | -2.6595E-03 | 1.3831E-04 | 1.3943E-05 | 0 |
| 8 | 0 | -1.1893E-03 | -7.7499E-06 | 6.3923E-07 | 0 |
| 10 | 0 | 5.2402E-03 | 2.0206E-04 | 1.1566E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 2, Numerical Data 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 2, Numerical Data 2 in text.md |
| f_2 | focal length | position 2 | 4.4012 | mm | 0.0176 | printed | Embodiment 2, Numerical Data 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 2, Numerical Data 2 in text.md |
| f_3 | focal length | position 3 | 5.7504 | mm | 0.023 | printed | Embodiment 2, Numerical Data 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 2, Numerical Data 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
