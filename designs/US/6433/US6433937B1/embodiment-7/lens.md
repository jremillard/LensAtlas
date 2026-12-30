# Endoscope objective, 6 elements, 1 to 1.302 mm

- lens: US6433937B1/embodiment-7
- source: US6433937B1
- example: Seventh embodiment and table 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.302
- half_field_deg: 71.2 to 42
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 1 to 1.302 mm, with a half field of 71.2
to 42 degrees. The table gives 2 positions.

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
| 1 | 1 | 8.018 | 71.2 | 1.3577 | 0.1945 | 0 |
| 2 | 1.302 | 0.802 | 42 | 0.7942 | 0.758 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3237 | 1.883 / 40.78 | element 1 |
| 2 | 1.1931 | d2 | air |  |
| 3 | 1.5498 | 0.361 | 1.762 / 40.1 | element 2 |
| 4 | -5.0764 | 0.4397 | air |  |
| 5 | infinity | 0.4295 | air | stop |
| 6 | 7.2409 | 0.4194 | 1.755 / 52.32 | element 3 |
| 7 | -1.1665 | d7 | air |  |
| 8 | -0.7403 | 0.2405 | 1.84666 / 23.78 | element 4 |
| 9 | infinity | 0.5212 | 1.883 / 40.76 | element 5 |
| 10 | -1.4576 | 0.4009 | air |  |
| 11 | 4.0091 | 1.07 | 1.755 / 52.32 | element 6 |
| 12 | infinity | d12 | air | picks up the image: sensor cemented to the field lens, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Seventh embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 0 | mm | 0.05 | printed | Seventh embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 1.302 | mm | 0.00521 | printed | Seventh embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 0 | mm | 0.05 | printed | Seventh embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
