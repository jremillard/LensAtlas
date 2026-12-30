# Zoom lens, 9 elements, 4.39 to 13.28 mm, f/2.6 to 3.8

- lens: US6618210B2/embodiment-1
- source: US6618210B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.6 to 3.8
- half_field_deg: 30.8 to 10.75
- wavelength_um: 0.5876
- reading: AI

## Description

A small zoom lens by Olympus Optical Co., Ltd. for a digital camera. Three groups: the first is
negative, the second and the third are positive. For zooming the second and the third group move;
for focusing only the third group, a single lens, moves. 9 elements, 1 aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d8 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | infinity | 2.6 | 30.8 | 14.86375 | 3.86743 | 1.5 |
| 2 | 7.36 | infinity | 3 | 19.2 | 6.83898 | 4.28784 | 5.77836 |
| 3 | 13.28 | infinity | 3.8 | 10.75 | 1.4 | 3.41189 | 14.68381 |
| 4 | not given | 100 | not given | not given | 14.86375 | 3.58234 | 1.78509 |
| 5 | not given | 100 | not given | not given | 6.83898 | 3.71649 | 6.3497 |
| 6 | not given | 100 | not given | not given | 1.4 | 1.5 | 16.5957 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.3939 | 1.8 | 1.80518 / 25.42 | element 1 |
| 2 | 348.5738 | 0.1 | air |  |
| 3 | 15.7649 | 1 | 1.80610 / 40.92 | element 2 |
| 4 | 4.0548 | 2.8 | air |  |
| 5 | -11.4208 | 0.8 | 1.58913 / 61.14 | element 3 |
| 6 | 21.0401 | 0.1309 | air |  |
| 7 | 8.5617 | 1.8749 | 1.80518 / 25.42 | element 4 |
| 8 | 19.837 | d8 | air |  |
| 9 | infinity | 1 | air | stop |
| 10 | 9.2527 | 1.9 | 1.58913 / 61.14 | element 5 |
| 11 | -20.2043 | 0.1 | air |  |
| 12 | 6.8812 | 3.1 | 1.51633 / 64.14 | element 6 |
| 13 | -8.7661 | 1 | 1.80100 / 34.97 | element 7 |
| 14 | 7.3857 | 0.9 | air |  |
| 15 | 132.9473 | 1.6 | 1.58913 / 61.14 | element 8 |
| 16 | -62.6369 | d16 | air | asphere |
| 17 | 12.4195 | 2 | 1.48749 / 70.23 | element 9 |
| 18 | -20.1996 | d18 | air |  |
| 19 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 20 | infinity | 0.8 | air |  |
| 21 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 22 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 7.6443E-04 | 3.152E-05 | -6.3998E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 1 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 1 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.001 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
