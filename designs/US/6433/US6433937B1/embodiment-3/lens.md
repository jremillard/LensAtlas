# Endoscope objective, 6 elements, 1 to 1.096 mm

- lens: US6433937B1/embodiment-3
- source: US6433937B1
- example: Third embodiment and table 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.096
- half_field_deg: 68.35 to 41.3
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system". It has 6
elements with spherical surfaces only. The focal length is 1 to 1.096 mm, with a half field of 68.35
to 41.3 degrees. The table gives 2 positions.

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

| position | focal length | object distance | half field (deg) | d2 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 8.004 | 68.35 | 1.756 | 0.1945 | 0 |
| 2 | 1.096 | 0.8 | 41.3 | 1.1615 | 0.8315 | 0 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3232 | 1.883 / 40.78 | element 1 |
| 2 | 1.0879 | d2 | air |  |
| 3 | 1.8643 | 0.3887 | 1.762 / 40.1 | element 2 |
| 4 | -3.6291 | 0.439 | air |  |
| 5 | infinity | 0.381 | air | stop |
| 6 | 2.4647 | 0.2014 | 1.84666 / 23.78 | element 3 |
| 7 | 0.9172 | 0.6585 | 1.51633 / 64.14 | element 4 |
| 8 | -0.8866 | d8 | air |  |
| 9 | -0.8937 | 0.2593 | 1.51633 / 64.14 | element 5 |
| 10 | -498.8448 | 0.4802 | air |  |
| 11 | 3.2015 | 1.1 | 1.757 / 47.82 | element 6 |
| 12 | infinity | d12 | air | picks up the image: sensor cemented to the field lens, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Third embodiment and table 1, in text.md |
| bf_1 | paraxial image from the last surface | position 1 | 0 | mm | 0.05 | printed | Third embodiment and table 1, in text.md |
| f_2 | focal length | position 2 | 1.096 | mm | 0.00438 | printed | Third embodiment and table 1, in text.md |
| bf_2 | paraxial image from the last surface | position 2 | 0 | mm | 0.05 | printed | Third embodiment and table 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The two positions are for looking at far and at near tissue: one inner lens group moves, the
  object gets closer and the picture larger. The numbers are for a far focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
