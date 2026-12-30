# Endoscope objective, 6 elements, 1.447 to 1.463 mm

- lens: US12342984B2/example-2
- source: US12342984B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.447 to 1.463
- f_number: not given
- half_field_deg: 43.2325 to 42.3295
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, image
pickup apparatus, and endoscope". It has 6 elements with spherical surfaces only. The focal length
is 1.447 to 1.463 mm, with a half field of 43.2325 to 42.3295 degrees. A lens group inside moves to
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
| 1 | 1.447 | 43.2325 | 60 | 0.46428 | 0.35271 |
| 2 | 1.463 | 42.3295 | 30 | 0.36632 | 0.45067 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.79 | plane plate |
| 2 | infinity | d2 | air |  |
| 3 | infinity | 0.3 | 1.79192 / 25.68 | element 1 |
| 4 | 0.888 | 0.2945 | air |  |
| 5 | 6.2538 | 0.7075 | 1.93429 / 18.9 | element 2 |
| 6 | -3.2553 | 0.0622 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | infinity | 0.4 | 1.51825 / 64.14 | plane plate |
| 9 | infinity | 0.0979 | air |  |
| 10 | -3.4961 | 0.7874 | 1.88815 / 40.76 | element 3 |
| 11 | -1.558 | d11 | air |  |
| 12 | 12.1963 | 1.0302 | 1.69979 / 55.53 | element 4 |
| 13 | -1.3299 | 0.35 | 1.93429 / 18.9 | element 5 |
| 14 | -4.9364 | 0.08 | air |  |
| 15 | 4.8295 | 0.6 | 1.59143 / 61.14 | element 6 |
| 16 | infinity | 0.8 | 1.51825 / 64.14 | plane plate |
| 17 | infinity | 1.3 | 1.51825 / 64.14 | plane plate |
| 18 | infinity | 0.02 | 1.5119 / 64.05 | plane plate |
| 19 | infinity | 0.4 | 1.6135 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.447 | mm | 0.004 | printed | Various data of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.463 | mm | 0.004 | printed | Various data of Example 2 in text.md |
| bf_1 | paraxial image distance from the last surface of the table | position 1 | 0.4 | mm | 0.03 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial image distance from the last surface of the table | position 2 | 0.4 | mm | 0.03 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the index of the glasses at the e line (ne) and the Abbe number at the d line.
- The table was read by an AI from the text of the patent and traced before it was taken.
