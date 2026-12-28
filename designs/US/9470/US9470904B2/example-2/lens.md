# Zoom lens, 12 elements, 4.63 to 87.75 mm, f/3.61 to 6.96

- lens: US9470904B2/example-2
- source: US9470904B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 87.75
- f_number: 3.61 to 6.96
- half_field_deg: 40.59 to 2.49
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.63 to 87.75
mm at f/3.61 to 6.96, with a half field of 40.59 to 2.49 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d18 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.61 | 40.59 | 0.7 | 16.72 | 1.71 | 2.41 | 6.35 |
| 2 | 20.99 | 5 | 10.5 | 13.73 | 4.12 | 6.19 | 3.75 | 12.57 |
| 3 | 87.75 | 6.96 | 2.49 | 24.44 | 0.45 | 10.85 | 15.48 | 3.9 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.869 | 0.78 | 1.84666 / 23.9 | element 1 |
| 2 | 24.881 | 2.96 | 1.497 / 81.5 | element 2 |
| 3 | 516.824 | 0.13 | air |  |
| 4 | 26.877 | 2.02 | 1.713 / 53.9 | element 3 |
| 5 | 128.894 | d5 | air |  |
| 6 | 288.793 | 0.42 | 1.883 / 40.8 | element 4 |
| 7 | 5.491 | 2.88 | air |  |
| 8 | -19.224 | 0.4 | 1.804 / 46.6 | element 5 |
| 9 | 28.881 | 0.1 | air |  |
| 10 | 11.504 | 1.29 | 1.95906 / 17.5 | element 6 |
| 11 | 49.808 | d11 | air |  |
| 12 | 8.583 | 1.3 | 1.62263 / 58.2 | element 7, asphere |
| 13 | -29.609 | 1.1 | air | asphere |
| 14 | infinity | 1.3 | air | stop |
| 15 | 14.662 | 0.5 | 1.84666 / 23.9 | element 8 |
| 16 | 6.805 | 0.47 | air |  |
| 17 | 54.452 | 1.4 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -10.055 | d18 | air | asphere |
| 19 | -151.769 | 0.4 | 1.883 / 40.8 | element 10 |
| 20 | 26.078 | d20 | air |  |
| 21 | 15.946 | 2.54 | 1.7725 / 49.6 | element 11 |
| 22 | -28.396 | 0.5 | 1.92286 / 18.9 | element 12 |
| 23 | -77.555 | d23 | air |  |
| 24 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 25 | infinity | 1.33 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.276265 | -3.36198E-05 | 7.15722E-05 | -1.02976E-05 | 6.45194E-07 |
| 13 | 0 | 5.50979E-04 | 8.38511E-05 | -1.42898E-05 | 9.4181E-07 |
| 17 | 0 | 7.96626E-04 | 6.2801E-05 | -2.10515E-05 | 1.50759E-06 |
| 18 | -6.21035 | -5.18516E-04 | 7.06929E-05 | -1.56716E-05 | 9.30629E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.2 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.59 deg, position 1 | 3.33 | mm | 0.0666 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 20.99 | mm | 0.084 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.43 | mm | 0.0577 | printed | TABLE-US-00002 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 10.5 deg, position 2 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 87.75 | mm | 0.351 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 5.76 | mm | 0.0439 | printed | TABLE-US-00002 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.49 deg, position 3 | 3.88 | mm | 0.0776 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
