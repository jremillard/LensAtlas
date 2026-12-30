# Endoscope zoom objective, 8 elements, 1.04 to 1.47 mm, f/5.7 to 7.4

- lens: US10088666B2/example-1
- source: US10088666B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.04 to 1.47
- f_number: 5.7 to 7.4
- half_field_deg: 74.8 to 38.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope and variable power optical
system for the same". It has 8 elements with spherical surfaces only. The focal length is 1.04 to
1.47 mm at f/5.7 to 7.4, with a half field of 74.8 to 38.9 degrees. The second group moves together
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

| position | focal length | F-number | half field (deg) | object distance | d6 | d12 |
|---|---|---|---|---|---|---|
| 1 | 1.04 | 5.7 | 74.8 | 9.35 | 1.38 | 0.143 |
| 2 | 1.47 | 7.4 | 38.9 | 2.11 | 0.028 | 1.495 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.376 | 1.883 / 40.8 |  |
| 2 | 1.359 | 0.397 | air |  |
| 3 | -44.859 | 0.381 | 1.62041 / 60.3 |  |
| 4 | -5.196 | 0.188 | air |  |
| 5 | -1.552 | 0.984 | 1.84666 / 23.8 |  |
| 6 | -1.863 | d6 | air |  |
| 7 | infinity | 0.124 | air | stop |
| 8 | 1.905 | 0.839 | 1.83481 / 42.7 |  |
| 9 | 2.912 | 0.202 | air |  |
| 10 | 10.082 | 0.282 | 1.84666 / 23.8 |  |
| 11 | 1.54 | 0.547 | 1.6968 / 55.5 |  |
| 12 | -2.638 | d12 | air |  |
| 13 | 2.128 | 0.282 | 1.92286 / 18.9 |  |
| 14 | 1.339 | 0.34 | air |  |
| 15 | 1.962 | 0.566 | 1.7725 / 49.6 |  |
| 16 | 13.264 | 0.62 | air |  |
| 17 | infinity | 0.939 | 1.51407 / 73.4 | plane plate |
| 18 | infinity | 0.282 | 1.51 / 64.1 | plane plate |
| 19 | infinity | 0.049 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.04 | mm | 0.0104 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.47 | mm | 0.0147 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves.
- The table prints no distance behind the last cover glass. The value here is the paraxial focus,
  the mean of both positions; they agree within 0.003 mm.
- The patent prints an image height of 1.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
