# Zoom lens, 6 elements, 3.333 to 5.8802 mm, f/2.7964 to 3.6695

- lens: US7085072B2/embodiment-6
- source: US7085072B2
- example: Embodiment 6, Numerical Data 6 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 5.8802
- f_number: 2.7964 to 3.6695
- half_field_deg: 42.55 to 20.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 6 elements and 5 aspheric surfaces. The focal length is
3.333 to 5.8802 mm at f/2.7964 to 3.6695, with a half field of 42.55 to 20.25 degrees. The table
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
| 1 | 3.333 | 2.7964 | 42.55 | 1.44628 | 5.77777 | 2.72369 | 0.5 |
| 2 | 4.427 | 3.2051 | 28.2 | 3.13706 | 2.55314 | 4.25753 | 0.5 |
| 3 | 5.8802 | 3.6695 | 20.25 | 3.0659 | 0.85 | 6.03184 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.21 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | d3 | air |  |
| 4 | -8.02 | 1.34 | 1.5891 / 61.1 | element 2, asphere |
| 5 | 7.31 | 1.11 | 1.7552 / 27.5 | element 3 |
| 6 | 79.63 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.96 | 3 | 1.4875 / 70.2 | element 4, asphere |
| 9 | -36.76 | 1.14 | air |  |
| 10 | 8.53 | 1.62 | 1.6204 / 60.3 | element 5, asphere |
| 11 | -3.96 | 3 | 1.74 / 28.3 | element 6 |
| 12 | 69.04 | d12 | air | asphere |
| 13 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 14 | infinity | 0.2 | air |  |
| 15 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.0691E-04 | -2.3148E-06 | 2.2461E-07 | -1.5913E-09 |
| 4 | 0 | -5.9404E-04 | -1.08E-05 | -2.043E-06 | 0 |
| 8 | 0 | -9.3671E-04 | -1.4229E-05 | -4.4263E-06 | 0 |
| 10 | 0 | -2.2694E-03 | -9.8246E-05 | -2.1362E-05 | 0 |
| 12 | 0 | 1.5047E-04 | -1.1013E-04 | 7.591E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 6, Numerical Data 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 6, Numerical Data 6 in text.md |
| f_2 | focal length | position 2 | 4.427 | mm | 0.0177 | printed | Embodiment 6, Numerical Data 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 6, Numerical Data 6 in text.md |
| f_3 | focal length | position 3 | 5.8802 | mm | 0.0235 | printed | Embodiment 6, Numerical Data 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 6, Numerical Data 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- A4 of surface 4 is printed as +5.9404 x 10^-4; the negative sign is used: with it light on the
  axis comes together within 0.01 mm at all positions, with the printed one it misses by up to 0.26
  mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
