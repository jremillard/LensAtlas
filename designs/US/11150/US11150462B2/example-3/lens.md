# Zoom lens, 8 elements, 1.014 to 1.038 mm, f/2.95 to 3.04

- lens: US11150462B2/example-3
- source: US11150462B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.014 to 1.038
- f_number: 2.95 to 3.04
- half_field_deg: 72.5 to 66.8
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 8 elements
with spherical surfaces only. The focal length is 1.014 to 1.038 mm at f/2.95 to 3.04, with a half
field of 72.5 to 66.8 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | object distance | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 1.014 | 2.95 | 72.5 | 27.3 | 0.033 | 1.158 | 0.007653 |
| 2 | 1.038 | 3.04 | 66.8 | 8.95 | 0.614 | 0.577 | 0.007646 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.374 | 1.88815 / 40.76 | element 1 |
| 2 | 1.415 | 0.872 | air |  |
| 3 | infinity | 0.624 | 1.49557 / 75 |  |
| 4 | infinity | 0.418 | air |  |
| 5 | -3.206 | 0.484 | 1.51825 / 64.14 | element 2 |
| 6 | infinity | 2.462 | 1.88815 / 40.76 | element 3 |
| 7 | -3.748 | 0.052 | air |  |
| 8 | 3.608 | 0.796 | 1.48915 / 70.23 | element 4 |
| 9 | infinity | 0.296 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 3.292 | 0.468 | 1.80642 / 34.97 | element 5 |
| 12 | 2.384 | d12 | air |  |
| 13 | 4.293 | 1.42 | 1.77621 / 49.6 | element 6 |
| 14 | -1.744 | 0.499 | 1.93429 / 18.9 | element 7 |
| 15 | -4.691 | 0.936 | air |  |
| 16 | 8.017 | 1.4 | 1.51825 / 64.14 | element 8 |
| 17 | infinity | 0.56 | 1.51825 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.014 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 72.5 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 1.038 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
