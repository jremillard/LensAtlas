# Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.7 to 3.9

- lens: US6618210B2/embodiment-4
- source: US6618210B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.7 to 3.9
- half_field_deg: 30.8 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 8 elements, 2 aspheric surfaces.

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
| 1 | 4.39 | infinity | 2.7 | 30.8 | 17.04112 | 3.66129 | 1.5 |
| 2 | 7.36 | infinity | 3 | 19.05 | 7.81817 | 2.98472 | 6.20412 |
| 3 | 13.28 | infinity | 3.9 | 10.75 | 2.08524 | 3.33348 | 14.7594 |
| 4 | not given | 100 | not given | not given | 17.04112 | 3.36262 | 1.79867 |
| 5 | not given | 100 | not given | not given | 7.81817 | 2.40452 | 6.78432 |
| 6 | not given | 100 | not given | not given | 2.08524 | 1.5 | 16.59288 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.888 | 2 | 1.80518 / 25.42 | element 1 |
| 2 | -232.1113 | 0.1 | air |  |
| 3 | 66.0797 | 1 | 1.72916 / 54.68 | element 2 |
| 4 | 3.896 | 2.9328 | air |  |
| 5 | 102.4655 | 1.5 | 1.69350 / 53.21 | element 3 |
| 6 | 101.179 | d6 | air | asphere |
| 7 | infinity | 1 | air | stop |
| 8 | 10.5283 | 2 | 1.58913 / 61.14 | element 4 |
| 9 | -21.7004 | 0.1 | air |  |
| 10 | 6.4212 | 2.563 | 1.58913 / 61.14 | element 5 |
| 11 | 9.0162 | 1.4081 | air |  |
| 12 | -21.3483 | 1 | 1.80518 / 25.42 | element 6 |
| 13 | 8.9634 | 0.6094 | air |  |
| 14 | 22.471 | 1.6 | 1.80610 / 40.92 | element 7, asphere |
| 15 | -55.2464 | d15 | air |  |
| 16 | 13.0983 | 2 | 1.48749 / 70.23 | element 8 |
| 17 | -21.7808 | d17 | air |  |
| 18 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 19 | infinity | 0.8 | air |  |
| 20 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 21 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -9.4576E-04 | 2.89E-05 | -3.617E-06 |
| 14 | 0 | -8.5497E-04 | 6.5751E-06 | -1.9103E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 4 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 4 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.000 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
