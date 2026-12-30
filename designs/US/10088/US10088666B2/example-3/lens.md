# Endoscope zoom objective, 8 elements, 0.96 to 1.32 mm, f/6.9 to 8.9

- lens: US10088666B2/example-3
- source: US10088666B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.96 to 1.32
- f_number: 6.9 to 8.9
- half_field_deg: 74.4 to 35.5
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope and variable power optical
system for the same". It has 8 elements with spherical surfaces only. The focal length is 0.96 to
1.32 mm at f/6.9 to 8.9, with a half field of 74.4 to 35.5 degrees. The second group moves together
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

| position | focal length | F-number | half field (deg) | object distance | image height | d6 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.96 | 6.9 | 74.4 | 8.53 | 1 | 1.235 | 0.085 |
| 2 | 1.32 | 8.9 | 35.5 | 1.82 | 0.89 | 0.094 | 1.227 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.341 | 1.883 / 40.8 |  |
| 2 | 1.297 | 0.37 | air |  |
| 3 | -11.97 | 0.386 | 1.5927 / 35.3 |  |
| 4 | -3.153 | 0.291 | air |  |
| 5 | -1.003 | 0.619 | 1.7725 / 49.6 |  |
| 6 | -1.238 | d6 | air |  |
| 7 | infinity | 0.105 | air | stop |
| 8 | 1.254 | 0.817 | 1.883 / 40.8 |  |
| 9 | 1.227 | 0.199 | air |  |
| 10 | 5.125 | 0.256 | 1.84666 / 23.8 |  |
| 11 | 0.922 | 0.543 | 1.7725 / 49.6 |  |
| 12 | -2.153 | 0.065 | air |  |
| 13 | -6.885 | 0.256 | 1.84666 / 23.8 |  |
| 14 | -10.262 | d14 | air |  |
| 15 | 3.747 | 0.353 | 1.51742 / 52.4 |  |
| 16 | infinity | 0.589 | air |  |
| 17 | infinity | 0.852 | 1.51407 / 73.4 | plane plate |
| 18 | infinity | 0.256 | 1.51 / 64.1 | plane plate |
| 19 | infinity | 0.051 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.96 | mm | 0.0096 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.32 | mm | 0.0132 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves.
- The table prints no distance behind the last cover glass. The value here is the paraxial focus,
  the mean of both positions; they agree within 0.003 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
