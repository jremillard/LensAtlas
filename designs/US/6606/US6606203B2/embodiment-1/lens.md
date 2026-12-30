# Zoom eyepiece for binoculars or telescopes, 6 elements, 10 to 20 mm

- lens: US6606203B2/embodiment-1
- source: US6606203B2
- example: Embodiment 1, tables 1 and 2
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
| 1 | 10.01 | 30 | 2.69 | 33.79 | -18.85 |
| 2 | 14.21 | 28 | 11.64 | 19.07 | -13.08 |
| 3 | 20.01 | 25 | 17.01 | 5 | -4.39 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -178.8 | 1.07 | 1.80518 / 25.46 | element 1 |
| 2 | 12.97 | 8.6 | 1.77250 / 49.62 | element 2 |
| 3 | -22.39 | d3 | air |  |
| 4 | 30.72 | 8.6 | 1.80420 / 46.50 | element 3 |
| 5 | -38.44 | 2.15 | air |  |
| 6 | -29.07 | 2.15 | 1.51680 / 64.20 | element 4 |
| 7 | -76.78 | d7 | air |  |
| 8 | -47.8 | 4.3 | 1.74077 / 27.76 | element 5 |
| 9 | -28.92 | 1.07 | 1.51680 / 64.20 | element 6 |
| 10 | 35.8 | d10 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.01 | mm | 0.04004 | printed | table 2 |
| f_2 | focal length | position 2 | 14.21 | mm | 0.05684 | printed | table 2 |
| f_3 | focal length | position 3 | 20.01 | mm | 0.08004 | printed | table 2 |
| bf_1 | distance from the last surface to the image | position 1 | -18.85 | mm | 0.03 | printed | table 2, D10 |
| bf_2 | distance from the last surface to the image | position 2 | -13.08 | mm | 0.03 | printed | table 2, D10 |
| bf_3 | distance from the last surface to the image | position 3 | -4.39 | mm | 0.03 | printed | table 2, D10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies in front of the last surface, so d10 is negative. The patent prints it without a
  sign as "D10 (= -Bf)". The printed values fit within 0.01 mm.
- Stop: the eye point. Its distance is not in the tables.
- Field: half of the printed image angle.
- The table was read by an AI from the text of the patent and traced before it was taken.
