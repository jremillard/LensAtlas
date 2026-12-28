# Zoom lens, 8 elements, 1 to 1.025 mm, f/3.81 to 3.94

- lens: US11150462B2/example-4
- source: US11150462B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.025
- f_number: 3.81 to 3.94
- half_field_deg: 67.3 to 62.7
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 8 elements
with spherical surfaces only. The focal length is 1 to 1.025 mm at f/3.81 to 3.94, with a half field
of 67.3 to 62.7 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 3.81 | 67.3 | 27.5 | 0.034 | 1.012 | 0.000182 |
| 2 | 1.025 | 3.94 | 62.7 | 9.1 | 0.497 | 0.56 | -0.000309 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.395 | 1.88815 / 40.76 | element 1 |
| 2 | 1.408 | 0.85 | air |  |
| 3 | infinity | 0.635 | 1.49557 / 75 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | -4.017 | 0.492 | 1.51825 / 64.14 | element 2 |
| 6 | -21.659 | 2.784 | 1.88815 / 40.76 | element 3 |
| 7 | -3.554 | 0.052 | air |  |
| 8 | 2.623 | 0.779 | 1.48915 / 70.23 | element 4 |
| 9 | 6.603 | 0.299 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 3.03 | 0.475 | 1.85504 / 23.78 | element 5 |
| 12 | 2.132 | d12 | air |  |
| 13 | 3.312 | 1.448 | 1.77621 / 49.6 | element 6 |
| 14 | -2.363 | 0.501 | 1.93429 / 18.9 | element 7 |
| 15 | -18.495 | 0.638 | air |  |
| 16 | 2.855 | 2.08 | 1.51825 / 64.14 | element 8 |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 67.3 deg, position 1 | 0.944 | mm | 0.0189 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.025 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
