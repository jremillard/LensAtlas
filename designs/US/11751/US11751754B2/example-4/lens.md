# Zoom lens, 11 elements, 0.98 to 1.17 mm, f/4.43 to 5.03

- lens: US11751754B2/example-4
- source: US11751754B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.98 to 1.17
- f_number: 4.43 to 5.03
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, endoscope and endoscope system". It has 11 elements with spherical surfaces only. The
focal length is 0.98 to 1.17 mm at f/4.43 to 5.03. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | object distance | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 0.98 | 4.433 | not given | 17.3 | 1.57194 | 0.2103 |
| 2 | 1.17 | 5.034 | not given | 1.75 | 0.2573 | 1.52494 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.31 | 1.883 / 40.76 | element 1 |
| 2 | 1.185 | 1.4966 | air |  |
| 3 | -2.5987 | 0.2782 | 1.883 / 40.76 | element 2 |
| 4 | 1.8543 | 0.8726 | 1.80518 / 25.42 | element 3 |
| 5 | -3.1589 | 0.4373 | air |  |
| 6 | -4.4343 | 0.5238 | 1.51633 / 64.14 | element 4 |
| 7 | -2.0077 | 0.2805 | 1.883 / 40.76 | element 5 |
| 8 | -2.1264 | d8 | air |  |
| 9 | infinity | 0 | air | stop |
| 10 | 2.2209 | 0.4113 | 1.48749 / 70.23 | element 6 |
| 11 | -2.6888 | 0.2805 | 1.74077 / 27.79 | element 7 |
| 12 | -16.1353 | d12 | air |  |
| 13 | -9.7228 | 0.2805 | 1.48749 / 70.23 | element 8 |
| 14 | 1.9879 | 0.1414 | air |  |
| 15 | 2.9777 | 0.7659 | 1.51742 / 52.43 | element 9 |
| 16 | -1.6381 | 0.2805 | 1.95906 / 17.47 | element 10 |
| 17 | -2.4236 | 0.0542 | air |  |
| 18 | infinity | 0.2828 | 1.744 / 44.78 | element 11 |
| 19 | -8.2626 | 0.6812 | air |  |
| 20 | infinity | 5.2147 | 1.63854 / 55.38 |  |
| 21 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.98 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.17 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 1 mm at position 1: no field angle is given for it.
- Image height 1 mm at position 2: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image, object distance.
- The two positions are the zoom states WE and TE, each focused at its printed object distance d0
  (17.3 and 1.75); the image lies on the back face of the last block.
