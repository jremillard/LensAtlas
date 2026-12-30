# Endoscope objective, 7 elements, f/3.52 to 3.51

- lens: US9766437B2/example-2
- source: US9766437B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.52 to 3.51
- half_field_deg: 80.6 to 71.4
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 7
elements with spherical surfaces only. The second group moves for focusing on near objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | F-number | half field (deg) | object distance | d7 | d9 |
|---|---|---|---|---|---|
| 1 | 3.52 | 80.6 | 21 | 0.3171 | 2.56634 |
| 2 | 3.51 | 71.4 | 3.15 | 2.3141 | 0.56934 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.42 | 1.88815 / 40.76 |  |
| 2 | 1.2521 | 0.826 | air |  |
| 3 | infinity | 0.63 | 1.51965 / 75.00 | plane plate |
| 4 | infinity | 0.1817 | air |  |
| 5 | -4.1214 | 0.428 | 1.82017 / 46.62 |  |
| 6 | 1.882 | 0.7833 | 1.85504 / 23.78 |  |
| 7 | -10.0004 | d7 | air |  |
| 8 | 1.8257 | 0.4916 | 1.62409 / 36.26 |  |
| 9 | 1.8399 | d9 | air |  |
| 10 | infinity | 0.1045 | air | stop |
| 11 | 5.3546 | 1.4025 | 1.62409 / 36.26 |  |
| 12 | -1.239 | 0.294 | 1.93429 / 18.90 |  |
| 13 | -3.1201 | 0.0525 | air |  |
| 14 | 12.3705 | 0.554 | 1.62409 / 36.26 |  |
| 15 | -3.2966 | 0.6352 | air |  |
| 16 | infinity | 4.095 | 1.73234 / 54.68 | plane plate |
| 17 | infinity | 0.84 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface, object at the printed distance | position 1 | 0.84 | mm | 0.015 | printed | last thickness of the lens table in text.md |
| image_2 | image distance from the last surface, object at the printed distance | position 2 | 0.84 | mm | 0.015 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.694 mm.
- The patent prints no focal length. From the table it is 0.7109 mm and 0.7225 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
