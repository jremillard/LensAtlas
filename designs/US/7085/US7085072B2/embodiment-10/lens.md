# Zoom lens, 7 elements, 3.333 to 7.7859 mm, f/2.8 to 3.9352

- lens: US7085072B2/embodiment-10
- source: US7085072B2
- example: Embodiment 10, Numerical Data 10 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.333 to 7.7859
- f_number: 2.8 to 3.9352
- half_field_deg: 38.15 to 15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Optical path bending optical system and
electronic apparatus using the same". It has 7 elements and 7 aspheric surfaces. The focal length is
3.333 to 7.7859 mm at f/2.8 to 3.9352, with a half field of 38.15 to 15 degrees. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.333 | 2.8 | 38.15 | 7.29784 | 3.14566 | 1.00104 | 0.5 |
| 2 | 5.0941 | 3.4517 | 23.45 | 4.16653 | 5.54896 | 1.72905 | 0.5 |
| 3 | 7.7859 | 3.9352 | 15 | 0.85 | 3.56699 | 7.02754 | 0.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.74 | 3.5 | 1.8061 / 40.9 | element 1, asphere |
| 2 | infinity | 3.5 | 1.8061 / 40.9 | plate |
| 3 | infinity | 0.85 | air |  |
| 4 | -4.36 | 0.7 | 1.4875 / 70.2 | element 2, asphere |
| 5 | 8.18 | 1.05 | 1.7552 / 27.5 | element 3 |
| 6 | -120.52 | d6 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 3.93 | 1.24 | 1.4875 / 70.2 | element 4, asphere |
| 9 | 153.51 | 1.39 | air |  |
| 10 | 5.74 | 1.35 | 1.6204 / 60.3 | element 5, asphere |
| 11 | -4.54 | 0.7 | 1.6477 / 33.8 | element 6 |
| 12 | 5.83 | d12 | air | asphere |
| 13 | 13.19 | 2.55 | 1.4875 / 70.2 | element 7 |
| 14 | -17.08 | d14 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.1766E-03 | -4.8617E-06 | -3.3372E-07 | 1.2244E-08 |
| 4 | 0 | -1.0748E-03 | 7.6963E-05 | 8.2193E-06 | 0 |
| 6 | 0 | 1.5654E-04 | 3.2747E-05 | 1.9473E-06 | 0 |
| 8 | 0 | 1.8044E-04 | -1.7714E-05 | 3.8209E-06 | 0 |
| 10 | 0 | -2.6367E-03 | -1.8042E-04 | -4.7846E-05 | 0 |
| 12 | 0 | 2.0298E-03 | -1.9021E-04 | -1.3554E-05 | 0 |
| 14 | 0 | -4.1699E-04 | -1.0364E-05 | -3.3037E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.333 | mm | 0.0133 | printed | Embodiment 10, Numerical Data 10 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.5 | mm | 0.08 | printed | Embodiment 10, Numerical Data 10 in text.md |
| f_2 | focal length | position 2 | 5.0941 | mm | 0.0204 | printed | Embodiment 10, Numerical Data 10 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.5 | mm | 0.08 | printed | Embodiment 10, Numerical Data 10 in text.md |
| f_3 | focal length | position 3 | 7.7859 | mm | 0.0311 | printed | Embodiment 10, Numerical Data 10 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.5 | mm | 0.08 | printed | Embodiment 10, Numerical Data 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first element is a prism that turns the light by 90 degrees. Surface 2 is its mirror face at
  45 degrees; the light path is unfolded here, so surface 2 is a flat surface inside the glass. The
  patent gives the numbers of surface 1 for the direction behind the mirror; the signs of its radius
  and of its aspheric terms are turned here. With that the entrance surface is concave, the first
  lens group is negative as the text says, and the focal lengths and the image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
