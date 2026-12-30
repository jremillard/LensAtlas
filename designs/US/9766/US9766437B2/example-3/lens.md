# Endoscope objective, 7 elements, f/3.59

- lens: US9766437B2/example-3
- source: US9766437B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.59
- half_field_deg: 80.4 to 70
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
| 1 | 3.59 | 80.4 | 19.6 | 0.8886 | 2.35204 |
| 2 | 3.59 | 70 | 2.94 | 2.68265 | 0.55799 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.392 | 1.88815 / 40.76 |  |
| 2 | 1.1978 | 0.7258 | air |  |
| 3 | infinity | 0.539 | 1.51965 / 75.00 | plane plate |
| 4 | infinity | 0.0916 | air |  |
| 5 | -8.5445 | 0.3562 | 1.82017 / 46.62 |  |
| 6 | 2.0068 | 0.6236 | 1.93429 / 18.9 |  |
| 7 | 9.6984 | d7 | air |  |
| 8 | 1.7412 | 0.4266 | 1.85504 / 23.78 |  |
| 9 | 1.6907 | d9 | air |  |
| 10 | infinity | 0.0434 | air | stop |
| 11 | 4.8299 | 1.21 | 1.57392 / 52.95 |  |
| 12 | -1.1335 | 0.2744 | 2.01169 / 28.27 |  |
| 13 | -2.2552 | 0.049 | air |  |
| 14 | 14.3813 | 0.5466 | 1.48915 / 70.23 |  |
| 15 | -2.5615 | 0.5929 | air |  |
| 16 | infinity | 4.508 | 1.73234 / 54.68 | plane plate |
| 17 | infinity | 0.784 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface, object at the printed distance | position 1 | 0.784 | mm | 0.015 | printed | last thickness of the lens table in text.md |
| image_2 | image distance from the last surface, object at the printed distance | position 2 | 0.784 | mm | 0.015 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.648 mm.
- The patent prints no focal length. From the table it is 0.659 mm and 0.6767 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
