# Endoscope objective, 6 elements, 1 to 1.232 mm

- lens: US6433937B1/embodiment-5
- source: US6433937B1
- example: Fifth embodiment and table 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.232
- half_field_deg: 71.25 to 41.45
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 1 to 1.232 mm, with a half field of 71.25
to 41.45 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | half field (deg) | d2 | d7 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 8.156 | 71.25 | 1.3374 | 0.1917 | 0 |
| 2 | 1.232 | 0.816 | 41.45 | 0.7305 | 0.7986 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3293 | 1.883 / 40.78 | element 1 |
| 2 | 1.1762 | d2 | air |  |
| 3 | 1.9023 | 0.3961 | 1.762 / 40.1 | element 2 |
| 4 | -3.652 | 0.4473 | air |  |
| 5 | infinity | 0.3359 | air | stop |
| 6 | 6.2917 | 0.7524 | 1.755 / 52.32 | element 3 |
| 7 | -1.1695 | d7 | air |  |
| 8 | -0.7799 | 0.2447 | 1.755 / 52.32 | element 4 |
| 9 | -6.3073 | 0.4078 | 1.883 / 40.76 | element 5 |
| 10 | -1.8595 | 0.4078 | air |  |
| 11 | 4.0782 | 1.08 | 1.757 / 47.82 | element 6 |
| 12 | infinity | d12 | air | picks up the image: sensor cemented to the field lens, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Fifth embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 0 | mm | 0.05 | printed | Fifth embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 1.232 | mm | 0.00493 | printed | Fifth embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 0 | mm | 0.05 | printed | Fifth embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
