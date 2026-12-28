# Surgical microscope variable objective, 5 elements, 257.33 to 352.92 mm

- lens: US9766443B2/fig-3
- source: US9766443B2
- example: Fig 3
- type: microscope zoom objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 257.33 to 352.92
- wavelength_um: 0.5461
- reading: AI

## Description

A surgical microscope variable objective by CARL ZEISS MEDITEC AG from the patent "Varioscope
optical unit and microscope having a varioscope optical unit". It has 5 elements with spherical
surfaces only. The focal length is 257.33 to 352.92 mm (calculated, not printed). The table gives 2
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
| 1 | not given | 13 | 199.09 |
| 2 | not given | 2 | 316.77 |

The other spaces are the same at every position.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.8 | 6.6 | 1.4349 / 94.46 | element 1, CAF2 |
| 2 | -64 | 2 | 1.7254 / 34.39 | element 2, KZFS8 |
| 3 | -133 | 0.2 | air |  |
| 4 | 120 | 3 | 1.4349 / 94.46 | element 3, CAF2 |
| 5 | -470 | d5 | air |  |
| 6 | -470 | 2 | 1.5001 / 64.9 | element 4, BK3 |
| 7 | 37 | 2.8 | 1.8017 / 28.19 | element 5, LAF9 |
| 8 | 49.6 | d8 | air | to the specimen |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface of the table | position 1 | 199.09 | mm | 0.796 | printed | printed distance to the specimen |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 316.77 | mm | 1.27 | printed | printed distance to the specimen |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints glass names. The indices are those of the makers' catalogs.
- **Doubtful value** `bf_2` (calculated 314.31): The table itself gives 314.31, 0.78% from the
  printed value. The other position agrees with the table.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
