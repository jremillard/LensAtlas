# Endoscope zoom objective, 8 elements, 1 to 1.39 mm, f/10.2 to 13.1

- lens: US10088666B2/example-2
- source: US10088666B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.39
- f_number: 10.2 to 13.1
- half_field_deg: 74.2 to 41.1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope and variable power optical
system for the same". It has 8 elements with spherical surfaces only. The focal length is 1 to 1.39
mm at f/10.2 to 13.1, with a half field of 74.2 to 41.1 degrees. The second group moves together
with the stop. The magnification rises for close observation.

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

| position | focal length | F-number | half field (deg) | object distance | d6 | d14 |
|---|---|---|---|---|---|---|
| 1 | 1 | 10.2 | 74.2 | 8.93 | 1.244 | 0.081 |
| 2 | 1.39 | 13.1 | 41.1 | 1.96 | 0.027 | 1.298 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.358 | 1.883 / 40.8 |  |
| 2 | 1.341 | 0.344 | air |  |
| 3 | -15.373 | 0.433 | 1.5927 / 35.3 |  |
| 4 | -3.355 | 0.26 | air |  |
| 5 | -1.113 | 0.727 | 1.7725 / 49.6 |  |
| 6 | -1.374 | d6 | air |  |
| 7 | infinity | 0.109 | air | stop |
| 8 | 1.315 | 0.856 | 1.883 / 40.8 |  |
| 9 | 1.231 | 0.212 | air |  |
| 10 | 5.476 | 0.269 | 1.84666 / 23.8 |  |
| 11 | 1.03 | 0.599 | 1.7725 / 49.6 |  |
| 12 | -1.845 | 0.053 | air |  |
| 13 | -3.99 | 0.269 | 1.76182 / 26.5 |  |
| 14 | -8.437 | d14 | air |  |
| 15 | 3.615 | 0.388 | 1.51742 / 52.4 |  |
| 16 | infinity | 0.622 | air |  |
| 17 | infinity | 0.896 | 1.51407 / 73.4 | plane plate |
| 18 | infinity | 0.269 | 1.51 / 64.1 | plane plate |
| 19 | infinity | 0.049 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.39 | mm | 0.0139 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves.
- The table prints no distance behind the last cover glass. The value here is the paraxial focus,
  the mean of both positions; they agree within 0.003 mm.
- The patent prints an image height of 1.05 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
