# Zoom lens, 8 elements, 4.41 to 13.24 mm, f/2.8 to 4.9

- lens: US6618210B2/embodiment-6
- source: US6618210B2
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.41 to 13.24
- f_number: 2.8 to 4.9
- half_field_deg: 30.7 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 3 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d15 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.41 | infinity | 2.8 | 30.7 | 13.30207 | 4.11833 | 0.56074 |
| 2 | 8.79 | infinity | 3.7 | 15.55 | 3.83944 | 1.56989 | 6.6868 |
| 3 | 13.24 | infinity | 4.9 | 10.75 | 1.0996 | 2.20463 | 10.92554 |
| 4 | not given | 100 | not given | not given | 13.30207 | 3.67469 | 1.00438 |
| 5 | not given | 100 | not given | not given | 3.83944 | 0.54024 | 7.71645 |
| 6 | not given | 100 | not given | not given | 1.0996 | 0.21287 | 12.9173 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.7934 | 2.096 | 1.77250 / 49.60 | element 1 |
| 2 | 4.5435 | 2.7386 | air |  |
| 3 | 13.0787 | 0.8405 | 1.58313 / 59.38 | element 2, asphere |
| 4 | 6.3354 | 1.1498 | air |  |
| 5 | 7.3765 | 1.2782 | 1.76182 / 26.52 | element 3 |
| 6 | 11.294 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 25.9146 | 1.1797 | 1.69350 / 53.21 | element 4 |
| 9 | 756.1108 | 0.4844 | air |  |
| 10 | 4.5059 | 1.712 | 1.74100 / 52.64 | element 5, asphere |
| 11 | 22.9535 | 0.5539 | air |  |
| 12 | 46.0232 | 1.4469 | 1.80518 / 25.42 | element 6 |
| 13 | 4.4336 | 0.5653 | air |  |
| 14 | 10.6033 | 0.9423 | 1.69350 / 53.21 | element 7 |
| 15 | 236.81 | d15 | air | asphere |
| 16 | 7.1938 | 1.1173 | 1.51633 / 64.14 | element 8 |
| 17 | 14.3445 | d17 | air |  |
| 18 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 1.36 | 1.54771 / 62.84 | filter or cover plate |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 22 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 7.3055E-04 | 1.4909E-05 | 1.3224E-06 |
| 10 | 0 | -2.2984E-04 | -2.1835E-05 | 7.9507E-07 |
| 15 | 0 | 1.851E-03 | -9.5323E-06 | 4.1304E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.013 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 8.79 | mm | 0.026 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 13.24 | mm | 0.04 | printed | lens table of Embodiment 6 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 6 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A8 of surface 15 without its minus sign.
- For surface 10 the patent prints A6 = -2.1835E-03 and then a second "A6" = 7.9507E-07. The second
  one is A8, and the first one is -2.1835E-05: with it the blur on the axis at full aperture is at
  most 0.011 mm, with -2.1835E-04 or -2.1835E-06 it is more than ten times larger.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.001 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
