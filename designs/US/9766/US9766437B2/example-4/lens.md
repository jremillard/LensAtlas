# Endoscope objective, 7 elements, f/3.42

- lens: US9766437B2/example-4
- source: US9766437B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.42
- half_field_deg: 65.6 to 62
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
| 1 | 3.42 | 65.6 | 22 | 0.32602 | 2.77813 |
| 2 | 3.42 | 62 | 3.3 | 2.52093 | 0.58323 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.44 | 1.88815 / 40.76 |  |
| 2 | 1.4956 | 0.6649 | air |  |
| 3 | infinity | 0.715 | 1.51965 / 75.00 | plane plate |
| 4 | infinity | 0.229 | air |  |
| 5 | -5.8091 | 0.4486 | 1.88815 / 40.76 |  |
| 6 | 2.1545 | 1.6075 | 1.85504 / 23.78 |  |
| 7 | -9.0988 | d7 | air |  |
| 8 | 2.0446 | 0.5475 | 1.70442 / 30.13 |  |
| 9 | 2.0342 | d9 | air |  |
| 10 | infinity | 0.1028 | air | stop |
| 11 | 4.7908 | 1.5177 | 1.59667 / 35.31 |  |
| 12 | -1.3254 | 0.33 | 1.97189 / 17.47 |  |
| 13 | -3.0836 | 0.0722 | air |  |
| 14 | 32.9197 | 0.5799 | 1.70442 / 30.13 |  |
| 15 | -3.4904 | 0.6655 | air |  |
| 16 | infinity | 3.9225 | 1.73234 / 54.68 | plane plate |
| 17 | infinity | 0.88 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface, object at the printed distance | position 1 | 0.88 | mm | 0.015 | printed | last thickness of the lens table in text.md |
| image_2 | image distance from the last surface, object at the printed distance | position 2 | 0.88 | mm | 0.015 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.727 mm.
- The patent prints no focal length. From the table it is 0.7978 mm and 0.8024 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
