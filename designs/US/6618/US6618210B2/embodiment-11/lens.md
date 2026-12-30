# Zoom lens, 7 elements, 4.39 to 13.28 mm, f/2.78 to 4.35

- lens: US6618210B2/embodiment-11
- source: US6618210B2
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.78 to 4.35
- half_field_deg: 29.65 to 10.65
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 7 elements, 3 aspheric surfaces.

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

| position | focal length | object distance | F-number | half field (deg) | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | infinity | 2.78 | 29.65 | 12.05238 | 3.80706 | 2.45821 |
| 2 | 7.36 | infinity | 3.28 | 18.75 | 5.51069 | 3.23467 | 6.38167 |
| 3 | 13.28 | infinity | 4.35 | 10.65 | 1.4 | 3.30769 | 13.60995 |
| 4 | not given | 100 | not given | not given | 12.05238 | 3.53882 | 2.72645 |
| 5 | not given | 100 | not given | not given | 5.51069 | 2.65713 | 6.95921 |
| 6 | not given | 100 | not given | not given | 1.4 | 1.5 | 15.41765 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.2293 | 1.5 | 1.52540 / 56.25 | element 1 |
| 2 | 5.8997 | 1.4 | air | asphere |
| 3 | 72.0533 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 3.7137 | 1.8 | air |  |
| 5 | 5.3208 | 1.5235 | 1.78470 / 26.29 | element 3 |
| 6 | 7.3093 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 4.6247 | 2.5 | 1.69350 / 53.21 | element 4, asphere |
| 9 | -13.22 | 1 | 1.78470 / 26.29 | element 5 |
| 10 | 9.8161 | 0.6 | air |  |
| 11 | 8.9607 | 1.0589 | 1.52540 / 56.25 | element 6, asphere |
| 12 | 9.9956 | d12 | air |  |
| 13 | 10.8186 | 1.7 | 1.48749 / 70.23 | element 7 |
| 14 | -34.457 | d14 | air |  |
| 15 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 18 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.2448E-04 | -5.722E-05 | -2.5069E-07 |
| 8 | 0 | 2.6425E-04 | -1.141E-05 | 1.678E-06 |
| 11 | 0 | -4.3533E-03 | -9.799E-05 | -4.1447E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 11 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 11 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power of ten of A6 of surface 11 without its minus sign.
- The table names its surface 13 a second time "r10".
- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.001 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
