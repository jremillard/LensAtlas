# Endoscope objective, 13 elements, 1 to 2.188 mm

- lens: US6433937B1/embodiment-10
- source: US6433937B1
- example: Tenth embodiment and table 2, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 2.188
- half_field_deg: 65.35 to 20.25
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 13
elements with spherical surfaces only. The focal length is 1 to 2.188 mm, with a half field of 65.35
to 20.25 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d12 | d15 | d24 |
|---|---|---|---|---|---|---|
| 1 | 1 | 8.44 | 65.35 | 0.1983 | 2.5899 | 2.5704 |
| 2 | 2.188 | 1.409 | 20.25 | 2.4116 | 0.3767 | 2.5704 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3027 | 1.883 / 40.78 | element 1 |
| 2 | 0.9703 | 0.5098 | air |  |
| 3 | infinity | 0.3609 | 1.514 / 75 | element 2 |
| 4 | infinity | 0.0175 | air |  |
| 5 | infinity | 0.2328 | 1.51633 / 64.15 | element 3 |
| 6 | infinity | 0.5254 | air |  |
| 7 | -3.7253 | 0.5239 | 1.84666 / 23.78 | element 4 |
| 8 | 3.7253 | 0.4482 | 1.51742 / 52.43 | element 5 |
| 9 | -1.5512 | 0.0882 | air |  |
| 10 | 2.5908 | 0.5239 | 1.51633 / 64.14 | element 6 |
| 11 | -2.5908 | 0.0255 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -2.8644 | 0.1746 | 1.6968 / 55.53 | element 7 |
| 14 | 1.3271 | 0.4191 | 1.80518 / 25.42 | element 8 |
| 15 | 2.6298 | d15 | air |  |
| 16 | infinity | 0.7975 | 1.72916 / 54.68 | element 9 |
| 17 | -3.1159 | 1.3849 | air |  |
| 18 | 3.1159 | 0.7975 | 1.72916 / 54.68 | element 10 |
| 19 | infinity | 0.1946 | air |  |
| 20 | -8.6404 | 0.291 | 1.84666 / 23.78 | element 11 |
| 21 | 2.078 | 1.2224 | 1.6228 / 57.05 | element 12 |
| 22 | -13.009 | 0.1106 | air |  |
| 23 | infinity | 0.2328 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Tenth embodiment and table 2, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 2.5704 | mm | 0.05 | printed | Tenth embodiment and table 2, in text.md |
| f_2 | focal length | position 2 | 2.188 | mm | 0.00875 | printed | Tenth embodiment and table 2, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 2.5704 | mm | 0.05 | printed | Tenth embodiment and table 2, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The text prints "2.188. m" for the near focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
