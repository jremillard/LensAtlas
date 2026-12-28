# Zoom lens, 12 elements, 13.93 to 48.5 mm, f/5.6 to 6.3

- lens: US11249290B2/data-4
- source: US11249290B2
- example: Numerical Data 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 13.93 to 48.5
- f_number: 5.6 to 6.3
- half_field_deg: 12.15 to 3.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements with spherical surfaces only. The focal length is 13.93 to
48.5 mm at f/5.6 to 6.3, with a half field of 12.15 to 3.54 degrees. The table gives 2 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 13.93 | 5.6 | 12.15 | 0.6 | 11.83 | 9.49 | 2.41 |
| 2 | 48.5 | 6.3 | 3.54 | 11.68 | 0.75 | 3 | 8.91 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.738 | 0.92 | 1.60311 / 60.6 | element 1 |
| 2 | 46.884 | 0.15 | air |  |
| 3 | 14.448 | 0.45 | 1.85478 / 24.8 | element 2 |
| 4 | 10.573 | 1.63 | 1.48749 / 70.2 | element 3 |
| 5 | 217.638 | d5 | air |  |
| 6 | 218.923 | 0.4 | 1.7725 / 49.6 | element 4 |
| 7 | 12.813 | 0.84 | air |  |
| 8 | -9.498 | 0.4 | 1.7725 / 49.6 | element 5 |
| 9 | 90.407 | 0.94 | 1.95906 / 17.5 | element 6 |
| 10 | -27.553 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 17.92 | 1.74 | 1.60311 / 60.6 | element 7 |
| 13 | -6.487 | 0.4 | 2.001 / 29.1 | element 8 |
| 14 | -12.55 | 0.2 | air |  |
| 15 | 30.857 | 1.03 | 1.48749 / 70.2 | element 9 |
| 16 | -26.736 | d16 | air |  |
| 17 | 20.745 | 1.41 | 1.53172 / 48.8 | element 10 |
| 18 | -9.069 | 1.46 | air |  |
| 19 | -6.37 | 0.4 | 1.6968 / 55.5 | element 11 |
| 20 | 13.959 | d20 | air |  |
| 21 | -15 | 0.5 | 1.48749 / 70.2 | element 12 |
| 22 | -20 | 1 | air |  |
| 23 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.93 | mm | 0.0557 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 3.03 | mm | 0.0121 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 12.15 deg, position 1 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 48.5 | mm | 0.194 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.03 | mm | 0.0243 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 3.54 deg, position 2 | 3 | mm | 0.06 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih_1` (calculated 2.93767): the printed height is that without distortion.
- **Doubtful value** `bf_2` (calculated 3.00339): printed BF 3.03 (also the table distance 1.0 +
  0.8/1.51633 + 1.5) differs from the paraxial focus 3.003 at the tele end.
