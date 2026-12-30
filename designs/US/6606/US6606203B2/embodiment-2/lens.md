# Zoom eyepiece for binoculars or telescopes, 6 elements, 10 to 20 mm

- lens: US6606203B2/embodiment-2
- source: US6606203B2
- example: Embodiment 2, tables 3 and 4
- type: eyepiece
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10 to 20
- half_field_deg: 30 to 25
- wavelength_um: 0.5876
- reading: AI

## Description

An eyepiece with a focal length from 10 to 20 mm, by Fuji Photo Optical. The group at the eye stands
still. The two others move against each other. The picture that the telescope makes lies inside the
eyepiece, between the moving groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The patent lists the lens from the eye, and so does this file.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | half field (deg) | d3 | d7 | d10 |
|---|---|---|---|---|---|
| 1 | 10 | 30 | 3.52 | 31.85 | -15.72 |
| 2 | 14.2 | 28 | 12.43 | 18.18 | -10.96 |
| 3 | 20 | 25 | 18.54 | 5.47 | -4.35 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -282.13 | 1.07 | 1.78471 / 25.72 | element 1 |
| 2 | 15.76 | 8.6 | 1.72000 / 50.34 | element 2 |
| 3 | -21.16 | d3 | air |  |
| 4 | 31.07 | 8.6 | 1.72000 / 50.34 | element 3 |
| 5 | -32.54 | 2.15 | air |  |
| 6 | -23.22 | 2.15 | 1.71736 / 29.50 | element 4 |
| 7 | -32.18 | d7 | air |  |
| 8 | -78.89 | 1.07 | 1.62041 / 60.34 | element 5 |
| 9 | 13.01 | 4.3 | 1.78471 / 25.72 | element 6 |
| 10 | 25.66 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.04 | printed | table 4 |
| f_2 | focal length | position 2 | 14.2 | mm | 0.0568 | printed | table 4 |
| f_3 | focal length | position 3 | 20 | mm | 0.08 | printed | table 4 |
| bf_1 | distance from the last surface to the image | position 1 | -15.72 | mm | 0.03 | printed | table 4, D10 |
| bf_2 | distance from the last surface to the image | position 2 | -10.96 | mm | 0.03 | printed | table 4, D10 |
| bf_3 | distance from the last surface to the image | position 3 | -4.35 | mm | 0.03 | printed | table 4, D10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies in front of the last surface, so d10 is negative. The patent prints it without a
  sign as "D10 (= -Bf)". The printed values fit within 0.01 mm.
- Stop: the eye point. Its distance is not in the tables.
- Field: half of the printed image angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
