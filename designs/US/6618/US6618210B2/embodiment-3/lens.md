# Zoom lens, 7 elements, 4.39 to 13.28 mm, f/2.7 to 4.1

- lens: US6618210B2/embodiment-3
- source: US6618210B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 4.39 to 13.28
- f_number: 2.7 to 4.1
- half_field_deg: 30.75 to 10.75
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
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | F-number | half field (deg) | d6 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.39 | infinity | 2.7 | 30.75 | 17.09115 | 4.72311 | 1.5 |
| 2 | 7.36 | infinity | 3.1 | 19.1 | 7.30302 | 3.8053 | 6.53742 |
| 3 | 13.28 | infinity | 4.1 | 10.75 | 1.4 | 3.35776 | 15.30673 |
| 4 | not given | 100 | not given | not given | 17.09115 | 4.41989 | 1.80322 |
| 5 | not given | 100 | not given | not given | 7.30302 | 3.23129 | 7.11143 |
| 6 | not given | 100 | not given | not given | 1.4 | 1.5 | 17.16449 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.2493 | 1.95 | 1.84666 / 23.78 | element 1 |
| 2 | -65.0991 | 0.6808 | air |  |
| 3 | -444.0763 | 1 | 1.77250 / 49.60 | element 2 |
| 4 | 3.9935 | 3.8998 | air |  |
| 5 | -137.8476 | 1.8521 | 1.80610 / 40.92 | element 3, asphere |
| 6 | -51.1701 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 7.7924 | 2.2 | 1.58913 / 61.14 | element 4 |
| 9 | -22.141 | 0.1 | air |  |
| 10 | 7.3555 | 2.9 | 1.51633 / 64.14 | element 5 |
| 11 | -7.3364 | 1 | 1.83400 / 37.16 | element 6 |
| 12 | 7.7514 | 0.9 | air |  |
| 13 | infinity | 1.2 | 1.58913 / 61.14 | filter or cover plate |
| 14 | -589.1299 | d14 | air | asphere |
| 15 | 15.6009 | 2 | 1.48749 / 70.23 | element 7 |
| 16 | -17.1493 | d16 | air |  |
| 17 | infinity | 1.9 | 1.54771 / 62.84 | filter or cover plate |
| 18 | infinity | 0.8 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | 1.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | 6.1115E-04 | 6.3032E-07 | 1.3229E-06 |
| 14 | 0 | 9.8979E-04 | 1.9313E-05 | 4.2402E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.013 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 7.36 | mm | 0.022 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 13.28 | mm | 0.04 | printed | lens table of Embodiment 3 in text.md |
| image_1 | paraxial image distance from the last surface | position 1 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |
| image_2 | paraxial image distance from the last surface | position 2 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |
| image_3 | paraxial image distance from the last surface | position 3 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |
| image_4 | paraxial image distance from the last surface | position 4 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |
| image_5 | paraxial image distance from the last surface | position 5 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |
| image_6 | paraxial image distance from the last surface | position 6 | 1.15 | mm | 0.012 | printed | lens table of Embodiment 3 in text.md: the last space |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 4 to 6 are the same three settings, focused on an object at 100 mm. The patent prints
  their spaces only, not their F-number and field. The calculated image stays within 0.000 mm of its
  printed place in all six positions, which proves the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
