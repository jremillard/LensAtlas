# Endoscope objective, 7 elements, 0.953 to 1 mm

- lens: US6433937B1/embodiment-2
- source: US6433937B1
- example: Second embodiment and table 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.953 to 1
- half_field_deg: 66.4 to 54.3
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 0.953 to 1 mm, with a half field of 66.4
to 54.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d4 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 11.94 | 66.4 | 0.3878 | 0.2388 | 1.3435 |
| 2 | 0.953 | 0.796 | 54.3 | 0.1892 | 0.4321 | 1.3435 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3214 | 1.883 / 40.78 | element 1 |
| 2 | 0.8888 | 0.5016 | air |  |
| 3 | infinity | 0.1592 | 1.52287 / 59.89 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | infinity | 0.4776 | 1.883 / 40.76 | element 3 |
| 6 | -1.6329 | 0.601 | air |  |
| 7 | infinity | 0.2468 | 1.514 / 75 | element 4 |
| 8 | infinity | 0.2399 | air | stop |
| 9 | 6.936 | 0.5174 | 1.755 / 52.32 | element 5 |
| 10 | -0.8236 | d10 | air |  |
| 11 | -0.559 | 0.199 | 1.7847 / 26.29 | element 6 |
| 12 | infinity | 0.597 | 1.762 / 40.1 | element 7 |
| 13 | -1.2736 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Second embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 1.3435 | mm | 0.05 | printed | Second embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 0.953 | mm | 0.00381 | printed | Second embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 1.3435 | mm | 0.05 | printed | Second embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
