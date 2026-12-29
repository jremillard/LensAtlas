# Tube lens, 3 elements, 265.15 mm

- lens: US7289271B2/fig-1
- source: US7289271B2
- example: Fig 1
- type: microscope tube lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 265.15
- wavelength_um: 0.5461
- reading: AI

## Description

A tube lens by Carl Zeiss Jena GmbH from the patent "Tube lens unit with chromatically compensating
effect". It has 3 elements with spherical surfaces only. The focal length is 265.15 mm (calculated,
not printed).

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number from the catalog of the glass maker.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: 126 in front of surface 1, as printed in the patent.
- Aperture: not given. No expected value depends on it. Use F/20 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.634 | 6 | 1.530193 / 76.98 | element 1, N-PK51 |
| 2 | -117.15 | 25.1 | air |  |
| 3 | -55.033 | 2 | 1.723415 / 50.62 | element 2, N-LAK10 |
| 4 | 49.048 | 3.5 | 1.677635 / 32.25 | element 3, N-SF5 |
| 5 | infinity | 167 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 167 | mm | 0.668 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints glass names. The indices are those of the makers' catalogs.
- The table was read by an AI from the page images of the PDF. The printed values were calculated
  from it with a separate paraxial program. A second AI then compared this file with the patent.
- Stop: it is the exit pupil of the objective.
