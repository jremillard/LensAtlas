# Surgical microscope variable objective, 5 elements, 261.48 to 358.74 mm

- lens: US9766443B2/fig-5
- source: US9766443B2
- example: Fig 5
- type: microscope zoom objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 261.48 to 358.74
- wavelength_um: 0.5461
- reading: AI

## Description

A surgical microscope variable objective by CARL ZEISS MEDITEC AG from the patent "Varioscope
optical unit and microscope having a varioscope optical unit". It has 5 elements with spherical
surfaces only. The focal length is 261.48 to 358.74 mm (calculated, not printed). The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number as printed.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not read here. Use surface 1. No expected value depends on it.
- Aperture: not read from the patent. No expected value depends on it. Use F/20 for drawings.
- Field: not read here.
- Specimen at the printed distance, the last thickness.

| position | focal length | d5 | d8 |
|---|---|---|---|
| 1 | not given | 13 | 199.2 |
| 2 | not given | 2 | 316.09 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 87.5 | 4 | 1.4349 / 94.46 | element 1, CAF2 |
| 2 | -215 | 0.2 | air |  |
| 3 | 90.5 | 4.5 | 1.4349 / 94.46 | element 2, CAF2 |
| 4 | -128 | 2 | 1.8017 / 28.19 | element 3, LAF9 |
| 5 | -470 | d5 | air |  |
| 6 | -470 | 2 | 1.5001 / 64.9 | element 4, BK3 |
| 7 | 37 | 2.8 | 1.8017 / 28.19 | element 5, LAF9 |
| 8 | 49.6 | d8 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 199.2 | mm | 0.797 | printed | printed distance to the specimen |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 316.09 | mm | 1.26 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints glass names. The indices are those of the makers' catalogs.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
