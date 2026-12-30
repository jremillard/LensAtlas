# Endoscope objective, 7 elements, f/3.53

- lens: US9766437B2/example-1
- source: US9766437B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- f_number: 3.53
- half_field_deg: 80.6 to 71.9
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
| 1 | 3.53 | 80.6 | 19.8 | 0.29898 | 2.40541 |
| 2 | 3.53 | 71.9 | 2.97 | 2.16902 | 0.53537 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.396 | 1.88815 / 40.76 |  |
| 2 | 1.1938 | 0.7619 | air |  |
| 3 | infinity | 0.594 | 1.51965 / 75.00 | plane plate |
| 4 | infinity | 0.1746 | air |  |
| 5 | -3.8364 | 0.4006 | 1.82017 / 46.62 |  |
| 6 | 1.7474 | 0.8067 | 1.85504 / 23.78 |  |
| 7 | -11.0669 | d7 | air |  |
| 8 | 1.76 | 0.451 | 1.62409 / 36.26 |  |
| 9 | 1.7806 | d9 | air |  |
| 10 | infinity | 0.0515 | air | stop |
| 11 | 4.2331 | 1.3358 | 1.57124 / 56.36 |  |
| 12 | -1.1682 | 0.2772 | 2.01169 / 28.27 |  |
| 13 | -2.2989 | 0.0495 | air |  |
| 14 | 10.8754 | 0.5384 | 1.51825 / 64.14 |  |
| 15 | -2.9156 | 0.5989 | air |  |
| 16 | infinity | 3.861 | 1.73234 / 54.68 | plane plate |
| 17 | infinity | 0.792 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_1 | image distance from the last surface, object at the printed distance | position 1 | 0.792 | mm | 0.015 | printed | last thickness of the lens table in text.md |
| image_2 | image distance from the last surface, object at the printed distance | position 2 | 0.792 | mm | 0.015 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 0.654 mm.
- The patent prints no focal length. From the table it is 0.666 mm and 0.6765 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
