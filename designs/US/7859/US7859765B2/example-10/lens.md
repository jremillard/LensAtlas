# Zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.43 to 6

- lens: US7859765B2/example-10
- source: US7859765B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.46 to 18.61
- f_number: 3.43 to 6
- half_field_deg: 33.52 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus equipped
with same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.46 to 18.61 mm at
f/3.43 to 6, with a half field of 33.52 to 11.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 6.46 | 3.43 | 33.525 | 0.4 | 14.02 | 5.04 | 7.9 |
| 2 | 10.9 | 4.45 | 18.95 | 3.35 | 6.17 | 7.86 | 9.97 |
| 3 | 18.61 | 6 | 11.055 | 0.5 | 1.8 | 15.56 | 9.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.7 | 1.883 / 40.76 | element 1 |
| 2 | 9.353 | 1.18 | air |  |
| 3 | infinity | 6.5 | 1.883 / 40.76 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 54.585 | 1.5 | 1.8061 / 40.92 | element 2, asphere |
| 6 | -21.467 | d6 | air | asphere |
| 7 | -15.367 | 0.8 | 1.883 / 40.76 | element 3 |
| 8 | 11.186 | 1.54 | 1.82114 / 24.06 | element 4 |
| 9 | -108.68 | d9 | air | asphere |
| 10 | infinity | -0.5 | air | stop |
| 11 | 5.595 | 2.3 | 1.58313 / 59.38 | element 5, asphere |
| 12 | 8.264 | 0.6 | 1.84666 / 23.78 | element 6 |
| 13 | 4.944 | 2.5 | 1.59201 / 67.02 | element 7 |
| 14 | -285.753 | d14 | air | asphere |
| 15 | -13.834 | 1 | 1.52542 / 55.78 | element 8, asphere |
| 16 | -18.397 | d16 | air |  |
| 17 | infinity | 0.5 | 1.53996 / 59.45 |  |
| 18 | infinity | 0.27 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.95494E-04 | -2.35465E-05 | -5.44605E-07 | 0 |
| 6 | 24.418 | 4.24267E-05 | -7.20819E-06 | -1.31597E-06 | 9.20504E-08 |
| 9 | 0 | -3.04196E-05 | 8.34662E-06 | -8.84818E-07 | 3.58403E-08 |
| 11 | 0 | -7.59773E-05 | 7.5659E-06 | -1.00701E-07 | 0 |
| 14 | 0 | 1.28869E-03 | 3.25747E-05 | 5E-06 | 0 |
| 15 | 0 | -1.76067E-04 | 6.45703E-05 | -8.47416E-06 | 4.24595E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.46 | mm | 0.0258 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 9.06 | mm | 0.0362 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.525 deg, position 1 | 3.6 | mm | 0.072 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 10.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 11.14 | mm | 0.0446 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 18.61 | mm | 0.0744 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 10.66 | mm | 0.0426 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
