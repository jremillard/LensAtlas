# Magnifying endoscope objective, 9 elements

- lens: US7764437B2/example-1
- source: US7764437B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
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
endoscope". It has 9 elements with spherical surfaces only. Its lens groups move from the usual view
to a magnified view of a near object. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | object distance | d5 | d7 | d10 | d14 | d17 |
|---|---|---|---|---|---|---|
| 1 | 10.9302 | 0.8079 | 0.1911 | 0.6345 | 0.5763 | 0.6879 |
| 2 | 3.2103 | 0.2405 | 1.1258 | 0.2672 | 0.5763 | 0.6879 |
| 3 | 1.758 | 0.2405 | 1.1258 | 0.2672 | 0.1758 | 1.0884 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3057 | 1.883 / 40.9 | element 1 |
| 2 | 0.8064 | 0.7644 | air |  |
| 3 | -9.8211 | 0.2675 | 1.834 / 37.2 | element 2 |
| 4 | 1.2184 | 0.9019 | 1.48749 / 70.2 | element 3 |
| 5 | -1.453 | d5 | air |  |
| 6 | 2.8778 | 0.6497 | 1.57135 / 53 | element 4 |
| 7 | -1.9766 | d7 | air |  |
| 8 | infinity | 0.2293 | 1.883 / 40.9 | element 5 |
| 9 | 1.5249 | 0.0413 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 1.5249 | 0.5733 | 1.58144 / 40.7 | element 6 |
| 12 | -9.4252 | 0.0764 | air |  |
| 13 | 1.7037 | 0.3057 | 1.83481 / 42.7 | element 7 |
| 14 | 1.0563 | d14 | air |  |
| 15 | 1.2184 | 1.093 | 1.48749 / 70.2 | element 8 |
| 16 | -1.0563 | 0.2675 | 1.84666 / 23.8 | element 9 |
| 17 | -4.8651 | d17 | air |  |
| 18 | infinity | 2.1402 | 1.5592 / 53.9 | plane plate |
| 19 | infinity | 0.0382 | air |  |
| 20 | infinity | 0.2293 | 1.51633 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification_1 | lateral magnification | position 1 | -0.0864 |  | 0.004 | printed | Table 1 in text.md |
| magnification_2 | lateral magnification | position 2 | -0.4054 |  | 0.004 | printed | Table 1 in text.md |
| magnification_3 | lateral magnification | position 3 | -0.6816 |  | 0.004 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The patent prints no focal length and no f-number.
- The table was read by an AI from the text of the patent and traced before it was taken.
