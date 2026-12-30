# Endoscope zoom objective, 7 elements, 1 to 1.28 mm, f/8.2 to 9.7

- lens: US10088666B2/example-4
- source: US10088666B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.28
- f_number: 8.2 to 9.7
- half_field_deg: 75.9 to 46.4
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope and variable power optical
system for the same". It has 7 elements with spherical surfaces only. The focal length is 1 to 1.28
mm at f/8.2 to 9.7, with a half field of 75.9 to 46.4 degrees. The second group moves together with
the stop. The magnification rises for close observation.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d4 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1 | 8.2 | 75.9 | 8.53 | 1.03 | 0.116 |
| 2 | 1.28 | 9.7 | 46.4 | 2.16 | 0.085 | 1.062 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.883 / 40.8 |  |
| 2 | 1.876 | 0.614 | air |  |
| 3 | -1.361 | 0.847 | 1.883 / 40.8 |  |
| 4 | -1.636 | d4 | air |  |
| 5 | infinity | 0.111 | air | stop |
| 6 | 1.592 | 0.695 | 1.883 / 40.8 |  |
| 7 | 1.465 | 0.315 | air |  |
| 8 | -4.358 | 0.434 | 1.804 / 46.6 |  |
| 9 | -1.471 | 0.131 | air |  |
| 10 | 12.713 | 0.548 | 1.883 / 40.8 |  |
| 11 | -1.853 | 0.255 | 1.95906 / 17.5 |  |
| 12 | -14.011 | d12 | air |  |
| 13 | 2.509 | 0.441 | 1.72916 / 54.7 |  |
| 14 | 4.185 | 0.618 | air |  |
| 15 | infinity | 0.85 | 1.51407 / 73.4 | plane plate |
| 16 | infinity | 0.255 | 1.51 / 64.1 | plane plate |
| 17 | infinity | 0.05 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.28 | mm | 0.0128 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves.
- The table prints no distance behind the last cover glass. The value here is the paraxial focus,
  the mean of both positions; they agree within 0.003 mm.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
