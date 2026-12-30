# Zoom lens, 7 elements, 4.41 to 13.28 mm, f/2.5 to 4.1

- lens: US6618210B2/embodiment-8
- source: US6618210B2
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.41 to 13.28
- f_number: 2.5 to 4.1
- half_field_deg: 30.7 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 7 elements, 2 aspheric surfaces.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d4 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.41 | infinity | 2.5 | 30.7 | 13.9137 | 1.11092 | 2.567 |
| 2 | 8.82 | infinity | 3.4 | 15.95 | 5.06449 | 4.87076 | 5.555 |
| 3 | 13.28 | infinity | 4.1 | 10.75 | 1.40646 | 9.20261 | 10.223 |
| 4 | not given | 100 | not given | not given | 13.9137 | 0.81599 | 2.86196 |
| 5 | not given | 100 | not given | not given | 5.06449 | 3.95939 | 6.46634 |
| 6 | not given | 100 | not given | not given | 1.40646 | 7.45519 | 11.97012 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.2415 | 1.2 | 1.69350 / 53.21 | element 1, asphere |
| 2 | 5.3 | 3.3438 | air |  |
| 3 | 8.0044 | 1.7471 | 1.80809 / 22.76 | element 2 |
| 4 | 9.9324 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 12.0603 | 1.45 | 1.69350 / 53.21 | element 3 |
| 7 | -518.8844 | 0.6334 | air |  |
| 8 | 5.9602 | 2.2477 | 1.74100 / 52.64 | element 4 |
| 9 | 35 | 1 | 1.84666 / 23.78 | element 5 |
| 10 | 6.0288 | 0.9627 | air |  |
| 11 | 8.4031 | 0.8 | 1.52540 / 56.25 | element 6 |
| 12 | 8.0498 | d12 | air | asphere |
| 13 | 58.0569 | 2.0662 | 1.51633 / 64.14 | element 7 |
| 14 | -10.8016 | d14 | air |  |
| 15 | infinity | 0.8 | 1.51633 / 64.14 | filter or cover plate |
| 16 | infinity | 1.36 | 1.54771 / 62.84 | filter or cover plate |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.2742E-04 | -1.0626E-05 | 1.6927E-07 |
| 12 | 0 | 2.306E-03 | -8.1827E-06 | 8.0844E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.013 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 8.82 | mm | 0.026 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 8 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.2 | mm | 0.012 | printed | lens table of Embodiment 8 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A6 of surface 12 without its minus sign.
- The patent prints 1.61533 / 64.14 for the glass of element 7. Two digits are exchanged: it is
  1.51633 / 64.14, as in the cover plates. With it all three printed focal lengths and the printed
  image distance come out.
- The patent prints 1.0626E-05 for A6 of surface 1. The minus sign is lost: with -1.0626E-05 the
  rays of a point at the edge of the wide-angle picture meet within 0.08 mm at a height of 2.50 mm,
  as in all other embodiments; as printed most of them do not get through the lens.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.001 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
