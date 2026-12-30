# Magnifying endoscope objective, 10 elements

- lens: US7764437B2/example-2
- source: US7764437B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujinon Corporation from the patent "Objective lens for
endoscope". It has 10 elements with spherical surfaces only. Its lens groups move from the usual
view to a magnified view of a near object. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 | d8 | d10 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 10.8102 | 0.7889 | 0.1888 | 0.1134 | 1.0071 | 0.5262 | 0.6804 |
| 2 | 3.02383 | 0.4292 | 0.5485 | 0.8137 | 0.3068 | 0.5262 | 0.6804 |
| 3 | 1.6253 | 0.4292 | 0.5485 | 0.8137 | 0.3068 | 0.0782 | 1.1284 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3024 | 1.883 / 40.8 | element 1 |
| 2 | 0.7806 | 1.0011 | air |  |
| 3 | -4.0791 | 0.2646 | 1.883 / 40.8 | element 2 |
| 4 | 0.9499 | 0.7257 | 1.53172 / 48.9 | element 3 |
| 5 | -1.1705 | d5 | air |  |
| 6 | 4.5575 | 0.4914 | 1.48749 / 70.2 | element 4 |
| 7 | -1.4772 | d7 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | infinity | 0.2268 | 1.883 / 40.8 | element 5 |
| 10 | 1.7636 | d10 | air |  |
| 11 | 1.7477 | 0.756 | 1.43875 / 95 | element 6 |
| 12 | -2.4155 | 0.0756 | air |  |
| 13 | 2.8472 | 0.8996 | 1.6727 / 32.1 | element 7 |
| 14 | -1.028 | 0.2646 | 1.883 / 40.8 | element 8 |
| 15 | 2.1495 | d15 | air |  |
| 16 | 1.6657 | 0.9903 | 1.603 / 65.5 | element 9 |
| 17 | -1.666 | 0.2646 | 1.84666 / 23.8 | element 10 |
| 18 | infinity | d18 | air |  |
| 19 | infinity | 2.1167 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.0378 | air |  |
| 21 | infinity | 0.2268 | 1.51633 / 64.1 | plane plate |
| 22 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1 | -0.0873 |  | 0.004 | printed | Table 2 in text.md |
| magnification_2 | lateral magnification | position 2 | -0.4347 |  | 0.004 | printed | Table 2 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.7319 |  | 0.004 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints no focal length and no f-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
