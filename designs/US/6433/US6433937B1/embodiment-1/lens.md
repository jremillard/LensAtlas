# Endoscope objective, 7 elements, 1 to 1.045 mm

- lens: US6433937B1/embodiment-1
- source: US6433937B1
- example: First embodiment and table 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.045
- half_field_deg: 65.45 to 46.1
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 7
elements with spherical surfaces only. The focal length is 1 to 1.045 mm, with a half field of 65.45
to 46.1 degrees. The table gives 2 positions.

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
| 1 | 1 | 9 | 65.45 | 0.5856 | 0.2163 | 1.2876 |
| 2 | 1.045 | 0.8 | 46.1 | 0.2611 | 0.5409 | 1.2876 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3021 | 1.883 / 40.78 | element 1 |
| 2 | 0.9265 | 0.3879 | air |  |
| 3 | infinity | 0.1492 | 1.52287 / 59.89 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 2.4685 | 0.3357 | 1.801 / 34.97 | element 3 |
| 6 | -2.4685 | 0.2914 | air |  |
| 7 | infinity | 0.2984 | 1.514 / 75 | element 4 |
| 8 | infinity | 0.317 | air | stop |
| 9 | infinity | 0.3916 | 1.744 / 44.78 | element 5 |
| 10 | -0.8146 | d10 | air |  |
| 11 | -0.5602 | 0.2238 | 1.7552 / 27.51 | element 6 |
| 12 | infinity | 0.5595 | 1.755 / 52.32 | element 7 |
| 13 | -1.1197 | d13 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | First embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 1.2876 | mm | 0.05 | printed | First embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 1.045 | mm | 0.00418 | printed | First embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 1.2876 | mm | 0.05 | printed | First embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
