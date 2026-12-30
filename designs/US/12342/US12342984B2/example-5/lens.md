# Endoscope objective, 6 elements, 1.416 to 1.425 mm

- lens: US12342984B2/example-5
- source: US12342984B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.416 to 1.425
- f_number: not given
- half_field_deg: 42.237 to 41.6625
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, image
pickup apparatus, and endoscope". It has 6 elements with spherical surfaces only. The focal length
is 1.416 to 1.425 mm, with a half field of 42.237 to 41.6625 degrees. A lens group inside moves to
focus from far to near. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.07 nm), the Abbe number at the d line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | object distance | d2 | d11 |
|---|---|---|---|---|---|
| 1 | 1.416 | 42.237 | 60 | 0.40331 | 0.22167 |
| 2 | 1.425 | 41.6625 | 30 | 0.35779 | 0.26718 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.79 | plane plate |
| 2 | infinity | d2 | air |  |
| 3 | 5.3167 | 0.3 | 1.65222 / 33.79 | element 1 |
| 4 | 0.7611 | 0.43 | air |  |
| 5 | -7.7094 | 0.4 | 1.97189 / 17.47 | element 2 |
| 6 | -3.0652 | 0.5227 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.4 | 1.523 / 66.5 | plane plate |
| 9 | infinity | 0.03 | air |  |
| 10 | -24.9434 | 0.35 | 1.88815 / 40.76 | element 3 |
| 11 | -1.5629 | d11 | air |  |
| 12 | -6.8273 | 1.1754 | 1.65425 / 58.55 | element 4 |
| 13 | -1.0062 | 0.4 | 1.93429 / 18.9 | element 5 |
| 14 | -2.49 | 0.08 | air |  |
| 15 | 5.9471 | 0.6 | 1.59143 / 61.14 | element 6 |
| 16 | infinity | 0.8 | 1.51825 / 64.14 | plane plate |
| 17 | infinity | 1.3 | 1.51825 / 64.14 | plane plate |
| 18 | infinity | 0.02 | 1.5119 / 64.05 | plane plate |
| 19 | infinity | 0.4 | 1.6135 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.416 | mm | 0.004 | printed | Various data of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.425 | mm | 0.004 | printed | Various data of Example 5 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.4 | mm | 0.03 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.4 | mm | 0.03 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index of the glasses at the e line (ne) and the Abbe number at the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
