# Zoom lens, 7 elements, 1.039 to 1.079 mm, f/2.99 to 3.11

- lens: US11150462B2/example-2
- source: US11150462B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.039 to 1.079
- f_number: 2.99 to 3.11
- half_field_deg: 71.8 to 65.2
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 7 elements
with spherical surfaces only. The focal length is 1.039 to 1.079 mm at f/2.99 to 3.11, with a half
field of 71.8 to 65.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d9 | d11 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1.039 | 2.99 | 71.8 | 27.3 | 0.033 | 1.3 | -0.003697 |
| 2 | 1.079 | 3.11 | 65.2 | 8.97 | 0.766 | 0.567 | -0.005681 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.39 | 1.88815 / 40.76 | element 1 |
| 2 | 1.373 | 1.087 | air |  |
| 3 | infinity | 0.624 | 1.49557 / 75 |  |
| 4 | infinity | 0.46 | air |  |
| 5 | -4.977 | 2.941 | 1.93429 / 18.9 | element 2 |
| 6 | -5.193 | 0.051 | air |  |
| 7 | 6.099 | 1.044 | 1.48915 / 70.23 | element 3 |
| 8 | -5.065 | 0.3 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 3.819 | 0.468 | 1.73429 / 28.46 | element 4 |
| 11 | 2.708 | d11 | air |  |
| 12 | 3.53 | 1.643 | 1.73234 / 54.68 | element 5 |
| 13 | -2.928 | 0.5 | 1.93429 / 18.9 | element 6 |
| 14 | -22.619 | 0.6 | air |  |
| 15 | infinity | 0.5 | 1.51825 / 64.14 |  |
| 16 | infinity | 0.78 | air |  |
| 17 | 2.808 | 1.5 | 1.51825 / 64.14 | element 7 |
| 18 | infinity | 0.55 | 1.56606 / 60.67 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.039 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 71.8 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 1.079 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
