# Relay lens for the field stop of a wafer stepper, 13 elements, magnification -4, 248 nm

- lens: US6717651B2/table-1
- source: US6717651B2
- example: Table 1 in text.md
- type: relay lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 8156
- magnification: -3.999
- wavelength_um: 0.24838
- reading: AI

## Description

A relay lens by Nikon Corporation from the patent "Exposure apparatus, method for manufacturing
thereof and method for manufacturing microdevice". It has 13 elements with spherical surfaces only.
The focal length is 8156 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index of silica glass at 248.38 nm.

## System

- Object at a distance of 30.72 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.4.
- Field: image heights up to 40.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -68.55 | 13.81 | 1.50834 | element 1 |
| 2 | -40.75 | 18.11 | air |  |
| 3 | -39.48 | 55 | 1.50834 | element 2 |
| 4 | -75.55 | 1 | air |  |
| 5 | -1988.7 | 43.85 | 1.50834 | element 3 |
| 6 | -150.26 | 2 | air |  |
| 7 | 160.42 | 38.48 | 1.50834 | element 4 |
| 8 | 2663.74 | 43.07 | air |  |
| 9 | 228.98 | 45 | 1.50834 | element 5 |
| 10 | 115.51 | 28.67 | air |  |
| 11 | infinity | 1.5 | 1.50834 | plane parallel plate |
| 12 | infinity | 69.45 | air |  |
| 13 | -78.85 | 37.23 | 1.50834 | element 6 |
| 14 | -111.96 | 1.06 | air |  |
| 15 | 508.91 | 55.65 | 1.50834 | element 7 |
| 16 | -890.32 | 36.53 | air |  |
| 17 | 196.4 | 35 | 1.50834 | element 8 |
| 18 | 2086.2 | 2.57 | air |  |
| 19 | 149.03 | 12.67 | 1.50834 | element 9 |
| 20 | 117.09 | 327.91 | air |  |
| 21 | 85.54 | 27.87 | 1.50834 | element 10 |
| 22 | 308.07 | 16.73 | air |  |
| 23 | -245.82 | 8.6 | 1.50834 | element 11 |
| 24 | 79.72 | 45 | air |  |
| 25 | -56.7 | 20 | 1.50834 | element 12 |
| 26 | -63.89 | 1.31 | air |  |
| 27 | 331.68 | 18 | 1.50834 | element 13 |
| 28 | -313.87 | 114.39 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | distance from the last surface to the image |  | 114.39 | mm | 0.3 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens images the field stop (blind) of the stepper, 30.72 mm in front of surface 1, onto the
  reticle. The numerical aperture on the side of the reticle is 0.10. The table gives the image 0.19
  mm behind the printed plane; no single number explains it for certain.
- The number 4.44 (beta) in the table belongs to the main projection lens of the stepper, not to
  this lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
