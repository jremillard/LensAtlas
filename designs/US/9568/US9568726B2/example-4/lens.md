# Endoscope objective, 6 elements, 1.005 to 0.995 mm, f/5.9 to 5.92

- lens: US9568726B2/example-4
- source: US9568726B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.005 to 0.995
- f_number: 5.9 to 5.92
- half_field_deg: 79.5 to 76.1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 6
elements with spherical surfaces only. The focal length is 1.005 to 0.995 mm at f/5.9 to 5.92, with
a half field of 79.5 to 76.1 degrees. One lens moves for focusing on near objects.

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
| 1 | 1.005 | 5.9 | 79.5 | 11.4 | 0.3185 | 0.677 |
| 2 | 0.995 | 5.92 | 76.1 | 4 | 0.5666 | 0.4289 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.32 | 1.883 / 40.76 |  |
| 2 | 0.8134 | 0.6081 | air |  |
| 3 | -3.3652 | 0.4 | 1.883 / 40.76 |  |
| 4 | -7.062 | d4 | air |  |
| 5 | 1.3621 | 0.48 | 1.64769 / 33.79 |  |
| 6 | 1.6153 | d6 | air |  |
| 7 | infinity | 0.085 | air | stop |
| 8 | 2.7557 | 1.036 | 1.58144 / 40.75 |  |
| 9 | -2.7539 | 0.7967 | air |  |
| 10 | 2.9158 | 1.07 | 1.58913 / 61.14 |  |
| 11 | -1.4447 | 0.425 | 1.92286 / 18.90 |  |
| 12 | -3.866 | 1.5479 | air |  |
| 13 | infinity | 0.6 | 1.521 / 65.13 | plane plate |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | plane plate |
| 15 | infinity | 0.01 | 1.513 / 64.00 | plane plate |
| 16 | infinity | 0.5 | 1.61062 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.005 | mm | 0.00402 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 0.995 | mm | 0.00398 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
