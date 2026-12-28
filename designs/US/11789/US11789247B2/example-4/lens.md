# Zoom lens, 10 elements, 6 to 17.7 mm, f/2.06 to 4.12

- lens: US11789247B2/example-4
- source: US11789247B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 17.7
- f_number: 2.06 to 4.12
- half_field_deg: 47.2 to 24.03
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
10 elements and 5 aspheric surfaces. The focal length is 6 to 17.7 mm at f/2.06 to 4.12, with a half
field of 47.2 to 24.03 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.06 | 47.2 | 20 | 2.02 | 3.8 | 6.89 |
| 2 | 9.59 | 3 | 37.85 | 9.61 | 4.25 | 6.69 | 7 |
| 3 | 17.7 | 4.12 | 24.03 | 2.22 | 7.58 | 15.39 | 6.52 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.476 | 1.4 | 1.4971 / 81.6 | element 1, asphere |
| 2 | 11.759 | 3.65 | air | asphere |
| 3 | 30.859 | 1 | 1.816 / 46.6 | element 2 |
| 4 | 9.361 | 6.71 | air |  |
| 5 | -17.261 | 0.75 | 1.497 / 81.5 | element 3 |
| 6 | -354.7 | 0.1 | air |  |
| 7 | 30.067 | 2.12 | 1.963 / 24.1 | element 4 |
| 8 | 176.162 | d8 | air |  |
| 9 | infinity | 0.5 | air | stop |
| 10 | 10.071 | 3.42 | 1.61881 / 63.9 | element 5, asphere |
| 11 | -37.037 | 3.19 | air | asphere |
| 12 | -52.61 | 0.5 | 1.881 / 40.1 | element 6 |
| 13 | 7.624 | 3.61 | 1.497 / 81.5 | element 7 |
| 14 | -25.637 | 0.1 | air |  |
| 15 | 22.723 | 1.78 | 1.59282 / 68.6 | element 8 |
| 16 | -22.742 | d16 | air |  |
| 17 | 57.767 | 0.55 | 1.88202 / 37.2 | element 9 |
| 18 | 16.033 | d18 | air | asphere |
| 19 | 2843.253 | 1.9 | 1.816 / 46.6 | element 10 |
| 20 | -28.065 | d20 | air |  |
| 21 | infinity | 0.59 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.71 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 8.22656E-05 | -5.11686E-07 | 2.31259E-09 | -5.57025E-12 | 0 |
| 2 | 0 | 3.18137E-05 | 1.93292E-08 | -1.36345E-08 | 1.34414E-10 | -8.97496E-13 |
| 10 | 0 | -6.73529E-05 | -4.40217E-07 | 1.25535E-08 | -3.35437E-10 | 0 |
| 11 | 0 | 9.50766E-05 | -3.20616E-07 | 3.06524E-09 | -1.45024E-10 | 0 |
| 18 | 0 | 7.60043E-05 | -1.62831E-06 | 1.26575E-07 | -7.3898E-09 | 1.65076E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.52 | mm | 0.0381 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 47.2 deg, position 1 | 6.48 | mm | 0.13 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.59 | mm | 0.0384 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 9.63 | mm | 0.0385 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 37.85 deg, position 2 | 7.46 | mm | 0.149 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 9.14 | mm | 0.0366 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 24.03 deg, position 3 | 7.89 | mm | 0.158 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 5.6278), `ih_2` (calculated 7.06934): the printed height is
  that without distortion.
