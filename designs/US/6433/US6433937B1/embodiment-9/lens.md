# Endoscope objective, 12 elements, 1 to 2.044 mm

- lens: US6433937B1/embodiment-9
- source: US6433937B1
- example: Ninth embodiment and table 1, in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 2.044
- half_field_deg: 65.55 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 12
elements with spherical surfaces only. The focal length is 1 to 2.044 mm, with a half field of 65.55
to 17.65 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d9 | d13 | d22 |
|---|---|---|---|---|---|---|
| 1 | 1 | 10 | 65.55 | 0.1463 | 2.52 | 2.89 |
| 2 | 2.044 | 1.5 | 17.65 | 2.3 | 0.3664 | 2.89 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3043 | 1.883 / 40.78 | element 1 |
| 2 | 0.9931 | 0.4974 | air |  |
| 3 | infinity | 0.3628 | 1.514 / 75 | element 2 |
| 4 | infinity | 0.6987 | air |  |
| 5 | -3.989 | 0.2926 | 1.84666 / 23.78 | element 3 |
| 6 | 3.989 | 0.5969 | 1.51633 / 64.14 | element 4 |
| 7 | -1.4818 | 0.2048 | air |  |
| 8 | 3.7958 | 0.4974 | 1.6968 / 55.53 | element 5 |
| 9 | -3.7958 | d9 | air |  |
| 10 | infinity | 0.1364 | air | stop |
| 11 | -2.8799 | 0.1756 | 1.6968 / 55.53 | element 6 |
| 12 | 1.3343 | 0.4214 | 1.80518 / 25.42 | element 7 |
| 13 | 2.6441 | d13 | air |  |
| 14 | infinity | 0.8018 | 1.72916 / 54.68 | element 8 |
| 15 | -3.1328 | 0.117 | air |  |
| 16 | 3.1328 | 0.8018 | 1.72916 / 54.68 | element 9 |
| 17 | infinity | 0.1908 | air |  |
| 18 | -8.6872 | 0.2926 | 1.84666 / 23.78 | element 10 |
| 19 | 2.0893 | 1.229 | 1.6223 / 57.05 | element 11 |
| 20 | -13.0794 | 0.1112 | air |  |
| 21 | infinity | 0.2341 | 1.51633 / 64.14 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Ninth embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 2.89 | mm | 0.05 | printed | Ninth embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 2.044 | mm | 0.00818 | printed | Ninth embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 2.89 | mm | 0.05 | printed | Ninth embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- Embodiments 4, 6 and 8 are not here: the text prints the tables of embodiments 3, 5 and 7 twice in
  their place.
- The table was read by an AI from the text of the patent and traced before it was taken.
