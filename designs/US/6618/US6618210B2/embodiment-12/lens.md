# Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.78 to 4.37

- lens: US6618210B2/embodiment-12
- source: US6618210B2
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.78 to 4.37
- half_field_deg: 29.65 to 10.65
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 4 aspheric surfaces.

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

| position | focal length | object distance | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | infinity | 2.78 | 29.65 | 13.24697 | 2.7793 | 3.4499 |
| 2 | 7.36 | infinity | 3.28 | 18.75 | 5.96984 | 2.08223 | 7.46635 |
| 3 | 13.28 | infinity | 4.37 | 10.65 | 1.4 | 3.25837 | 14.81779 |
| 4 | not given | 100 | not given | not given | 13.24697 | 2.51945 | 3.70974 |
| 5 | not given | 100 | not given | not given | 5.96984 | 1.5 | 8.04858 |
| 6 | not given | 100 | not given | not given | 1.4 | 1.5 | 16.57617 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3849 | 1.7982 | 1.58423 / 30.49 | element 1 |
| 2 | 9.8428 | 0.6 | air | asphere |
| 3 | 28.054 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 3.5362 | 3.0222 | air |  |
| 5 | 12.8838 | 1.2 | 1.58423 / 30.49 | element 3, asphere |
| 6 | 18.5909 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 26.1792 | 1.2 | 1.52540 / 56.25 | element 4, asphere |
| 9 | 51.3543 | 0.1 | air |  |
| 10 | 4.618 | 3.55 | 1.58913 / 61.14 | element 5 |
| 11 | -7.4 | 1 | 1.83400 / 37.16 | element 6 |
| 12 | 25.0466 | 0.6 | air |  |
| 13 | -16.5805 | 1.0589 | 1.52540 / 56.25 | element 7 |
| 14 | -24.7585 | d14 | air | asphere |
| 15 | 7.9289 | 1.8 | 1.48749 / 70.23 | element 8 |
| 16 | 39.2941 | d16 | air |  |
| 17 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -5.6589E-05 | -3.9492E-05 | 6.8699E-07 |
| 5 | 0 | 1.3917E-03 | -7.557E-05 | 7.7507E-06 |
| 8 | 0 | -8.7478E-05 | 1.2731E-05 | 9.8692E-07 |
| 14 | 0 | 3.1309E-03 | 1.0134E-04 | 1.5628E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 12 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 12 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A6 of surface 2 without its minus sign.
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.002 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
