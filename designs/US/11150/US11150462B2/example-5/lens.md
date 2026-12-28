# Zoom lens, 8 elements, 0.999 to 1.034 mm, f/3.04 to 3.15

- lens: US11150462B2/example-5
- source: US11150462B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.999 to 1.034
- f_number: 3.04 to 3.15
- half_field_deg: 73.4 to 66.2
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system". It has 8 elements
with spherical surfaces only. The focal length is 0.999 to 1.034 mm at f/3.04 to 3.15, with a half
field of 73.4 to 66.2 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | d8 | d10 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 0.999 | 3.04 | 73.4 | 26.5 | 0.032 | 1.162 | -0.000681 |
| 2 | 1.034 | 3.15 | 66.2 | 8.7 | 0.658 | 0.536 | -0.000652 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.378 | 1.88815 / 40.76 | element 1 |
| 2 | 1.373 | 1.583 | air |  |
| 3 | -2.673 | 0.463 | 1.51825 / 64.14 | element 2 |
| 4 | 9.531 | 2.338 | 1.88815 / 40.76 | element 3 |
| 5 | -4.189 | 0.05 | air |  |
| 6 | 4.059 | 0.745 | 1.48915 / 70.23 | element 4 |
| 7 | -11.662 | 0.285 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 3.272 | 0.442 | 1.80642 / 34.97 | element 5 |
| 10 | 2.339 | d10 | air |  |
| 11 | 3.579 | 1.382 | 1.77621 / 49.6 | element 6 |
| 12 | -2.919 | 0.488 | 1.97189 / 17.47 | element 7 |
| 13 | -13.679 | 0.32 | air |  |
| 14 | infinity | 0.4 | 1.515 / 75 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | 2.725 | 1.43 | 1.51825 / 64.14 | element 8 |
| 17 | infinity | 0.58 | 1.51825 / 64.14 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.999 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 73.4 deg, position 1 | 0.97 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.034 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
