# Endoscope objective, 6 elements, 1.072 to 1.056 mm, f/5.94 to 5.95

- lens: US9568726B2/example-1
- source: US9568726B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.072 to 1.056
- f_number: 5.94 to 5.95
- half_field_deg: 67.2 to 66
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with spherical surfaces only. The focal length is 1.072 to 1.056 mm at f/5.94 to 5.95, with
a half field of 67.2 to 66 degrees. One lens moves for focusing on near objects.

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
| 1 | 1.072 | 5.94 | 67.2 | 12.5 | 0.173 | 0.7325 |
| 2 | 1.056 | 5.95 | 66 | 4.5 | 0.4809 | 0.4246 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.883 / 40.76 |  |
| 2 | 0.9087 | 0.7537 | air |  |
| 3 | -1.293 | 0.48 | 1.883 / 40.76 |  |
| 4 | -1.5764 | d4 | air |  |
| 5 | 1.4374 | 0.54 | 1.883 / 40.76 |  |
| 6 | 1.5329 | d6 | air |  |
| 7 | infinity | 0.191 | air | stop |
| 8 | 2.6879 | 1.06 | 1.51633 / 64.14 |  |
| 9 | -2.6879 | 0.7537 | air |  |
| 10 | 2.8896 | 1.2 | 1.48749 / 70.23 |  |
| 11 | -1.4034 | 0.42 | 1.92286 / 18.90 |  |
| 12 | -2.6879 | 0.9999 | air |  |
| 13 | infinity | 0.6 | 1.521 / 65.13 | plane plate |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | plane plate |
| 15 | infinity | 0.01 | 1.513 / 64.00 | plane plate |
| 16 | infinity | 0.5 | 1.61062 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.072 | mm | 0.00429 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.056 | mm | 0.00422 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
