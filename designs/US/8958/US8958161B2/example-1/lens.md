# Zoom lens, 16 elements, 53.6 to 105.6 mm, f/2.34 to 2.81

- lens: US8958161B2/example-1
- source: US8958161B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 53.6 to 105.6
- f_number: 2.34 to 2.81
- half_field_deg: 13.75 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and projector using the same". It
has 16 elements with spherical surfaces only. The focal length is 53.6 to 105.6 mm at f/2.34 to
2.81, with a half field of 13.75 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d16 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 53.6 | 2.34 | 13.75 | 20.35 | 28.13 | 2.77 | 17.63 | 8.83 |
| 2 | 75.31 | 2.6 | 9.85 | 33.32 | 15.01 | 2.83 | 8.78 | 17.77 |
| 3 | 105.6 | 2.81 | 7.05 | 44.08 | 3.65 | 1.26 | 1.59 | 27.13 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.308 | 9.85 | 1.487 / 70.2 | element 1 |
| 2 | -106.082 | 3.16 | 1.72 / 46 | element 2 |
| 3 | -188.372 | 0.22 | air |  |
| 4 | 65.115 | 4.05 | 1.516 / 64.1 | element 3 |
| 5 | 90.459 | d5 | air |  |
| 6 | 238.217 | 1.65 | 1.603 / 60.6 | element 4 |
| 7 | 26.675 | 7.52 | air |  |
| 8 | -60.008 | 1.4 | 1.516 / 64.1 | element 5 |
| 9 | 30.708 | 3.4 | 1.799 / 42.2 | element 6 |
| 10 | 207.738 | d10 | air |  |
| 11 | infinity | 3.83 | air | stop |
| 12 | -25.981 | 1.83 | 1.698 / 30.1 | element 7 |
| 13 | 56.193 | 7.1 | 1.696 / 55.5 | element 8 |
| 14 | -46.339 | d14 | air |  |
| 15 | -479.991 | 4.05 | 1.808 / 22.7 | element 9 |
| 16 | -53.463 | d16 | air |  |
| 17 | 33.545 | 4.75 | 1.808 / 22.7 | element 10 |
| 18 | 63.732 | 4.19 | air |  |
| 19 | -119.184 | 2.53 | 1.516 / 64.1 | element 11 |
| 20 | -82.12 | 3.54 | air |  |
| 21 | 92.619 | 1.72 | 1.805 / 25.4 | element 12 |
| 22 | 20.404 | 13.75 | 1.603 / 60.6 | element 13 |
| 23 | -116.593 | 2.03 | air |  |
| 24 | -38.474 | 1.95 | 1.806 / 33.3 | element 14 |
| 25 | 38.482 | 7.35 | 1.516 / 64.1 | element 15 |
| 26 | -56.368 | d26 | air |  |
| 27 | 88.275 | 5.05 | 1.805 / 25.4 | element 16 |
| 28 | -167.93 | 3.94 | air |  |
| 29 | infinity | 1.5 | air |  |
| 30 | infinity | 28 | 1.516 / 64.1 |  |
| 31 | infinity | 7.82 | 1.516 / 64.1 |  |
| 32 | infinity | 2.04 | air |  |
| 33 | infinity | 19.5 | 1.805 / 25.4 |  |
| 34 | infinity | 3.1 | air |  |
| 35 | infinity | 1.32 | 1.516 / 64.1 |  |
| 36 | infinity | 2.08 | air |  |
| 37 | infinity | 0.7 | 1.516 / 64.1 |  |
| 38 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.6 | mm | 0.214 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.24 | mm | 0.0268 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.75 deg, position 1 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 75.31 | mm | 0.301 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.24 | mm | 0.0377 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.85 deg, position 2 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 105.6 | mm | 0.422 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.24 | mm | 0.0528 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.05 deg, position 3 | 13.1 | mm | 0.262 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_3` (calculated 1.3121): printed BF 1.24 is the fixed last spacing at all
  zooms; the paraxial focus at tele lies 0.07 mm behind it.
