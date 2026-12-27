# Zoom lens, 8 elements, 5.07 to 10.99 mm, f/3.3 to 4.15

- lens: US7760441B2/example-6
- source: US7760441B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.07 to 10.99
- f_number: 3.3 to 4.15
- half_field_deg: 40.96 to 19.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and imaging apparatus incorporating
the same". It has 8 elements and 4 aspheric surfaces. The focal length is 5.07 to 10.99 mm at f/3.3
to 4.15, with a half field of 40.96 to 19.18 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.07 | 3.3 | 40.96 | 0.3 | 11 | 5.28 | 2.59 |
| 2 | 7.34 | 3.68 | 28.56 | 2.05 | 7.12 | 5.31 | 4.23 |
| 3 | 10.99 | 4.15 | 19.18 | 5.14 | 4.79 | 6.71 | 5.08 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.184 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 14.448 | 2.8 | 1.72916 / 54.68 | element 2 |
| 3 | 1073.037 | d3 | air |  |
| 4 | 427.844 | 0.8 | 1.883 / 40.76 | element 3 |
| 5 | 4.572 | 2.24 | air |  |
| 6 | -39.093 | 0.5 | 1.52542 / 55.78 | element 4, asphere |
| 7 | 14.533 | 0.1 | air |  |
| 8 | 10.744 | 1.27 | 1.94595 / 17.98 | element 5 |
| 9 | 48.064 | d9 | air |  |
| 10 | infinity | -0.3 | air | stop |
| 11 | 4.104 | 2.18 | 1.497 / 81.61 | element 6, asphere |
| 12 | -13.761 | 0.1 | air | asphere |
| 13 | 6.192 | 1.22 | 2.10225 / 16.8 | element 7 |
| 14 | 3.854 | d14 | air | asphere |
| 15 | 10.5 | 1.8 | 1.52542 / 55.78 | element 8 |
| 16 | 110.541 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | -60.536 | -6.40505E-04 | 3.95672E-05 | -1.36935E-06 |
| 11 | -0.52 | -4.04394E-04 | -3.22695E-05 | 0 |
| 12 | 0 | -3.22817E-04 | 2.06984E-05 | 0 |
| 14 | -0.84 | 3.45125E-03 | 1.54943E-04 | 1.54344E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.07 | mm | 0.0203 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.25 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.96 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 7.34 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 5.89 | mm | 0.0236 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 10.99 | mm | 0.044 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.74 | mm | 0.027 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 4.21802), `ih_1` (calculated 3.46391), `bf_2` (calculated 5.84699), `bf_3` (calculated
  6.69139). The patent means something else, or the number was misread.
