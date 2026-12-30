# Endoscope objective, 6 elements, 0.998 to 0.99 mm, f/6 to 6.02

- lens: US9568726B2/example-2
- source: US9568726B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.998 to 0.99
- f_number: 6 to 6.02
- half_field_deg: 80.5 to 76.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with spherical surfaces only. The focal length is 0.998 to 0.99 mm at f/6 to 6.02, with a
half field of 80.5 to 76.5 degrees. One lens moves for focusing on near objects.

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
| 1 | 0.998 | 6 | 80.5 | 11.5 | 0.3216 | 0.7229 |
| 2 | 0.99 | 6.02 | 76.5 | 4 | 0.6444 | 0.4002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.883 / 40.76 |  |
| 2 | 0.8291 | 0.6274 | air |  |
| 3 | -2.4204 | 0.4 | 1.883 / 40.76 |  |
| 4 | -4.3174 | d4 | air |  |
| 5 | 1.5329 | 0.48 | 1.64769 / 33.79 |  |
| 6 | 1.7898 | d6 | air |  |
| 7 | infinity | 0.086 | air | stop |
| 8 | 3.087 | 1.16 | 1.62004 / 36.26 |  |
| 9 | -3.087 | 0.775 | air |  |
| 10 | 3.0998 | 1.06 | 1.58913 / 61.14 |  |
| 11 | -1.4374 | 0.32 | 1.92286 / 18.90 |  |
| 12 | -3.7166 | 1 | air |  |
| 13 | infinity | 0.7431 | 1.521 / 65.13 | plane plate |
| 14 | infinity | 0.5854 | air |  |
| 15 | infinity | 0.7 | 1.51633 / 64.14 | plane plate |
| 16 | infinity | 0.01 | 1.513 / 64.00 | plane plate |
| 17 | infinity | 0.5 | 1.61062 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.998 | mm | 0.00399 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.99 | mm | 0.00396 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
