# Endoscope zoom objective, 7 elements, 0.99 to 1.32 mm, f/5.7 to 7

- lens: US10088666B2/example-5
- source: US10088666B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.99 to 1.32
- f_number: 5.7 to 7
- half_field_deg: 80.5 to 42.9
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope zoom objective by Hoya (Pentax) from the patent "Endoscope and variable power optical
system for the same". It has 7 elements with spherical surfaces only. The focal length is 0.99 to
1.32 mm at f/5.7 to 7, with a half field of 80.5 to 42.9 degrees. The second group moves together
with the stop. The magnification rises for close observation.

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
| 1 | 0.99 | 5.7 | 80.5 | 8.36 | 1.274 | 0.396 |
| 2 | 1.32 | 7 | 42.9 | 1.71 | 0.167 | 1.502 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.335 | 1.883 / 40.8 |  |
| 2 | 1.819 | 0.637 | air |  |
| 3 | -1.257 | 0.838 | 1.883 / 40.8 |  |
| 4 | -1.589 | d4 | air |  |
| 5 | infinity | 0.067 | air | stop |
| 6 | 1.427 | 0.67 | 1.883 / 40.8 |  |
| 7 | 1.387 | 0.251 | air |  |
| 8 | -3.59 | 0.335 | 1.804 / 46.6 |  |
| 9 | -1.41 | 0.243 | air |  |
| 10 | -12.863 | 0.251 | 1.95906 / 17.5 |  |
| 11 | 3.069 | 0.503 | 1.7725 / 49.6 |  |
| 12 | -3.069 | d12 | air |  |
| 13 | 2.546 | 0.335 | 1.72916 / 54.7 |  |
| 14 | 3.875 | 0.574 | air |  |
| 15 | infinity | 0.75 | 1.51407 / 73.4 | plane plate |
| 16 | infinity | 0.27 | 1.51 / 63.0 | plane plate |
| 17 | infinity | 0.052 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.99 | mm | 0.0099 | printed | lens table in text.md |
| f_2 | focal length | position 2 | 1.32 | mm | 0.0132 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distances are calculated from the printed magnifications: the patent does not print the
  distances themselves.
- The table prints no distance behind the last cover glass. The value here is the paraxial focus,
  the mean of both positions; they agree within 0.003 mm.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
