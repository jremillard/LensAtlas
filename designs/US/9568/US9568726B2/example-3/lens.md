# Endoscope objective, 6 elements, 1.087 to 1.075 mm, f/6.09 to 6.11

- lens: US9568726B2/example-3
- source: US9568726B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.087 to 1.075
- f_number: 6.09 to 6.11
- half_field_deg: 68.6 to 66
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with spherical surfaces only. The focal length is 1.087 to 1.075 mm at f/6.09 to 6.11, with
a half field of 68.6 to 66 degrees. One lens moves for focusing on near objects.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d6 |
|---|---|---|---|---|---|---|
| 1 | 1.087 | 6.09 | 68.6 | 12.7 | 0.2014 | 0.7521 |
| 2 | 1.075 | 6.11 | 66 | 4.1 | 0.5257 | 0.428 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3185 | 1.883 / 40.76 |  |
| 2 | 0.8075 | 0.7856 | air |  |
| 3 | -1.4551 | 0.4706 | 1.883 / 40.76 |  |
| 4 | -1.7058 | d4 | air |  |
| 5 | 1.2793 | 0.54 | 1.883 / 40.76 |  |
| 6 | 1.284 | d6 | air |  |
| 7 | infinity | 0.1911 | air | stop |
| 8 | 2.8681 | 0.695 | 1.48749 / 70.23 |  |
| 9 | -3.3606 | 0.7488 | air |  |
| 10 | 2.0631 | 1.27 | 1.48749 / 70.23 |  |
| 11 | -1.3083 | 0.425 | 1.92286 / 18.90 |  |
| 12 | -2.7838 | 0.19 | air |  |
| 13 | infinity | 0.6 | 1.521 / 65.13 | plane plate |
| 14 | infinity | 1.2918 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.14 | plane plate |
| 16 | infinity | 0.01 | 1.513 / 64.00 | plane plate |
| 17 | infinity | 0.5 | 1.61062 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.087 | mm | 0.00435 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.075 | mm | 0.0043 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
