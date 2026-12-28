# Zoom lens, 13 elements, 5.18 to 77.84 mm, f/3.07 to 6.58

- lens: US8687283B2/example-4
- source: US8687283B2
- example: Numerical Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.18 to 77.84
- f_number: 3.07 to 6.58
- half_field_deg: 33.66 to 2.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 13 elements and 4 aspheric surfaces. The focal length is 5.18 to 77.84 mm at
f/3.07 to 6.58, with a half field of 33.66 to 2.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d23 | d25 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.18 | 3.07 | 33.66 | 0.54 | 1.07 | 14.41 | 0.87 | 7.9 | 6.89 |
| 2 | 22.15 | 4.72 | 8.85 | 8.93 | 2 | 1.72 | 12.62 | 3.75 | 11.07 |
| 3 | 77.84 | 6.58 | 2.54 | 15.47 | 0.8 | 0.3 | 15.23 | 12.2 | 2.55 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.988 | 1.1 | 1.84666 / 23.8 | element 1 |
| 2 | 18.954 | 4.32 | 1.497 / 81.5 | element 2 |
| 3 | 276.484 | 0.1 | air |  |
| 4 | 19.958 | 3.05 | 1.7725 / 49.6 | element 3 |
| 5 | 89.026 | d5 | air |  |
| 6 | 87.941 | 1.05 | 1.85135 / 40.1 | element 4 |
| 7 | 5.981 | 2.95 | air | asphere |
| 8 | -11.812 | 0.6 | 1.883 / 40.8 | element 5 |
| 9 | 13.923 | 0.1 | air |  |
| 10 | 12.756 | 1.96 | 1.94595 / 18 | element 6 |
| 11 | -28.527 | 0.1 | air |  |
| 12 | infinity | 8 | 1.834 / 37.2 |  |
| 13 | infinity | d13 | air |  |
| 14 | -10.778 | 0.6 | 1.744 / 44.8 | element 7 |
| 15 | -17.122 | d15 | air |  |
| 16 | 9.035 | 2.66 | 1.55332 / 71.7 | element 8, asphere |
| 17 | -21.218 | 1 | air | asphere |
| 18 | infinity | 1 | air | stop |
| 19 | 11.057 | 0.6 | 1.84666 / 23.8 | element 9 |
| 20 | 7.134 | 1.46 | air |  |
| 21 | 15.755 | 3.28 | 1.51742 / 52.4 | element 10 |
| 22 | -10.085 | 0.6 | 1.8061 / 33.3 | element 11 |
| 23 | -20.239 | d23 | air |  |
| 24 | -30.962 | 0.7 | 1.7725 / 49.6 | element 12 |
| 25 | 21.731 | d25 | air |  |
| 26 | 11.447 | 3.37 | 1.48749 / 70.2 | element 13, asphere |
| 27 | -17.876 | d27 | air |  |
| 28 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 29 | infinity | 1.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.307667 | -1.86268E-04 | -1.07618E-05 | 1.68517E-07 | -1.2473E-08 |
| 16 | -0.459926 | -1.01592E-04 | -7.23915E-07 | -2.32649E-08 | 0 |
| 17 | 7.16199 | 1.91526E-04 | 0 | 0 | 0 |
| 26 | 0 | -1.27346E-04 | -2.39191E-07 | -4.25156E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.18 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.79 | mm | 0.00716 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.66 deg, position 1 | 3.45 | mm | 0.069 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 22.15 | mm | 0.0886 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.79 | mm | 0.0111 | printed | TABLE-US-00004 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.85 deg, position 2 | 3.45 | mm | 0.069 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 77.84 | mm | 0.311 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.79 | mm | 0.0389 | printed | TABLE-US-00004 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.54 deg, position 3 | 3.45 | mm | 0.069 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf_1` (calculated 1.77926): printed BF 1.79 is constant over zoom; the
  paraxial focus from the rounded spaces is 1.779.
- **Doubtful value** `ih_1` (calculated 3.0579): the printed height is that without distortion.
- **Doubtful value** `bf_3` (calculated 1.74745): printed BF 1.79 is constant over zoom; the
  paraxial focus from the rounded spaces is 1.747.
