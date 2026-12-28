# Zoom lens, 19 elements, 53.5 to 105.6 mm, f/2.04 to 2.8

- lens: US8958161B2/example-2
- source: US8958161B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 53.5 to 105.6
- f_number: 2.04 to 2.8
- half_field_deg: 13.75 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and projector using the same". It
has 19 elements with spherical surfaces only. The focal length is 53.5 to 105.6 mm at f/2.04 to 2.8,
with a half field of 13.75 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d18 | d20 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 53.5 | 2.04 | 13.75 | 7.23 | 27.36 | 2.87 | 14.46 | 2.46 |
| 2 | 77.3 | 2.4 | 9.6 | 22.06 | 13.04 | 2.77 | 5.17 | 11.34 |
| 3 | 105.6 | 2.8 | 7.05 | 32.73 | 1.61 | 0.97 | 1.03 | 18.04 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.647 | 9.31 | 1.487 / 70.2 | element 1 |
| 2 | -118.4 | 3.23 | 1.723 / 37.9 | element 2 |
| 3 | -205.316 | 0.29 | air |  |
| 4 | 63.924 | 5.16 | 1.487 / 70.2 | element 3 |
| 5 | 91.543 | d5 | air |  |
| 6 | 39.391 | 5.93 | 1.487 / 70.2 | element 4 |
| 7 | 23.997 | 3.72 | air |  |
| 8 | 56.006 | 3.1 | 1.487 / 70.2 | element 5 |
| 9 | 32.162 | 5.88 | air |  |
| 10 | -105.22 | 1.54 | 1.487 / 70.2 | element 6 |
| 11 | 26.905 | 4.47 | 1.785 / 44.2 | element 7 |
| 12 | 118.493 | 1.81 | air |  |
| 13 | -72.147 | 1.39 | 1.772 / 49.6 | element 8 |
| 14 | -298.318 | d14 | air |  |
| 15 | infinity | 4.85 | air | stop |
| 16 | -25.226 | 1.65 | 1.698 / 30.1 | element 9 |
| 17 | 119.876 | 6.01 | 1.729 / 54.6 | element 10 |
| 18 | -41.881 | d18 | air |  |
| 19 | -130.062 | 3.89 | 1.808 / 22.7 | element 11 |
| 20 | -46.278 | d20 | air |  |
| 21 | 36.691 | 6.27 | 1.808 / 22.7 | element 12 |
| 22 | 114.965 | 1.51 | air |  |
| 23 | -4112.167 | 9.2 | 1.729 / 54.6 | element 13 |
| 24 | -112.067 | 2.44 | air |  |
| 25 | -239.84 | 2.42 | 1.805 / 25.4 | element 14 |
| 26 | 21.602 | 8.62 | 1.603 / 60.6 | element 15 |
| 27 | -85.738 | 1.42 | air |  |
| 28 | -39.819 | 1.77 | 1.806 / 33.2 | element 16 |
| 29 | 40.761 | 6.96 | 1.487 / 70.2 | element 17 |
| 30 | -57.571 | 4.92 | air |  |
| 31 | -251.923 | 2.88 | 1.497 / 81.5 | element 18 |
| 32 | -101.121 | d32 | air |  |
| 33 | 79.129 | 5.52 | 1.805 / 25.4 | element 19 |
| 34 | -218.787 | 3.84 | air |  |
| 35 | infinity | 1.5 | air |  |
| 36 | infinity | 28 | 1.516 / 64.1 |  |
| 37 | infinity | 7.82 | 1.516 / 64.1 |  |
| 38 | infinity | 2.04 | air |  |
| 39 | infinity | 19.5 | 1.805 / 25.4 |  |
| 40 | infinity | 3.1 | air |  |
| 41 | infinity | 1.32 | 1.516 / 64.1 |  |
| 42 | infinity | 2.08 | air |  |
| 43 | infinity | 0.7 | 1.516 / 64.1 |  |
| 44 | infinity | 1.24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.5 | mm | 0.214 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.25 | mm | 0.0267 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 13.75 deg, position 1 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 77.3 | mm | 0.309 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.25 | mm | 0.0386 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 9.6 deg, position 2 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 105.6 | mm | 0.422 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.25 | mm | 0.0528 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.05 deg, position 3 | 13.1 | mm | 0.262 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `bf_1` (calculated 1.18518): printed BF 1.25 is the nominal last spacing (table
  d=1.24), not the paraxial focus 1.19.
- **Doubtful value** `bf_2` (calculated 1.18437): printed BF 1.25 is the nominal last spacing, not
  the paraxial focus 1.18.
- **Doubtful value** `bf_3` (calculated 1.19494): printed BF 1.25 is the nominal last spacing, not
  the paraxial focus 1.19.
