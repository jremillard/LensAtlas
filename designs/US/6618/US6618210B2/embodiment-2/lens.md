# Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.8 to 4.1

- lens: US6618210B2/embodiment-2
- source: US6618210B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.8 to 4.1
- half_field_deg: 30.85 to 10.75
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
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d5 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | infinity | 2.8 | 30.85 | 15.85385 | 4.32351 | 1.5 |
| 2 | 7.36 | infinity | 3.1 | 19.05 | 6.54122 | 1.85062 | 6.89493 |
| 3 | 13.28 | infinity | 4.1 | 10.75 | 1.4 | 3.96678 | 15.29796 |
| 4 | not given | 100 | not given | not given | 15.85385 | 4.03823 | 1.78528 |
| 5 | not given | 100 | not given | not given | 6.54122 | 1.3 | 7.44555 |
| 6 | not given | 100 | not given | not given | 1.4 | 2 | 17.26474 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.0476 | 2.6 | 1.80518 / 25.42 | element 1 |
| 2 | -19.431 | 1 | 1.51823 / 58.90 | element 2 |
| 3 | 3.395 | 3.7624 | air |  |
| 4 | -33.9405 | 1.8749 | 1.80610 / 40.92 | element 3, asphere |
| 5 | -88.4233 | d5 | air |  |
| 6 | infinity | 1 | air | stop |
| 7 | 9.7867 | 1.9 | 1.58913 / 61.14 | element 4 |
| 8 | -24.5487 | 0.1 | air |  |
| 9 | 6.6104 | 3.1 | 1.51633 / 64.14 | element 5 |
| 10 | -13.6455 | 1 | 1.80100 / 34.97 | element 6 |
| 11 | 8.6857 | 0.9 | air |  |
| 12 | -87.4306 | 1.6 | 1.58913 / 61.14 | element 7 |
| 13 | 55.1334 | d13 | air | asphere |
| 14 | 12.8217 | 2 | 1.48749 / 70.23 | element 8 |
| 15 | -19.0137 | d15 | air |  |
| 16 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 17 | infinity | 0.8 | air |  |
| 18 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | 1.0487E-03 | -5.3327E-05 | 7.6639E-06 |
| 13 | 0 | 1.3444E-03 | 8.8157E-06 | 1.2513E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 2 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 2 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.000 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
