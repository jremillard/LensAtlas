# Zoom lens, 10 elements, 3.82 to 19.07 mm, f/1.65 to 3.68

- lens: US10310240B2/data-5
- source: US10310240B2
- example: Numerical Data 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.82 to 19.07
- f_number: 1.65 to 3.68
- half_field_deg: 60.2 to 12.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 3.82 to 19.07
mm at f/1.65 to 3.68, with a half field of 60.2 to 12.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d10 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.82 | 1.65 | 60.2 | 0.6 | 39.13 | 2.29 | 2.7 |
| 2 | 11.61 | 2.59 | 20.9 | 20.18 | 10.36 | 6.09 | 8.1 |
| 3 | 19.07 | 3.68 | 12.9 | 18.06 | 3.99 | 8.87 | 13.81 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.77 | 2.94 | 1.6968 / 55.5 | element 1 |
| 2 | 30.156 | d2 | air |  |
| 3 | 27.114 | 1.2 | 1.8515 / 40.8 | element 2 |
| 4 | 11.673 | 7.1 | air |  |
| 5 | 99.479 | 0.9 | 1.83481 / 42.7 | element 3 |
| 6 | 13.621 | 5.06 | air |  |
| 7 | -25.778 | 0.8 | 1.59522 / 67.7 | element 4 |
| 8 | 184.779 | 0.5 | air |  |
| 9 | 30.36 | 1.84 | 1.95906 / 17.5 | element 5 |
| 10 | 136.42 | d10 | air |  |
| 11 | 12.606 | 5.16 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -42.128 | 2.56 | air | asphere |
| 13 | infinity | 1 | air | stop |
| 14 | 14.863 | 0.5 | 2.00069 / 25.5 | element 7 |
| 15 | 8.67 | 3.91 | 1.4971 / 81.6 | element 8 |
| 16 | -17.442 | d16 | air | asphere |
| 17 | -114.952 | 0.5 | 1.60311 / 60.6 | element 9 |
| 18 | 7.894 | d18 | air |  |
| 19 | 19.095 | 3.23 | 1.497 / 81.5 | element 10 |
| 20 | -17.8 | 4.74 | air |  |
| 21 | infinity | 1.99 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.188582 | -5.62415E-05 | 1.97132E-07 | -7.99231E-10 | 5.49056E-11 |
| 12 | 0 | 1.09531E-04 | 3.87115E-07 | 4.10847E-10 | 8.94648E-11 |
| 16 | 1.66483 | 9.63946E-05 | -4.21155E-07 | 2.03346E-08 | -2.2322E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.82 | mm | 0.0153 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.55 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 60.2 deg, position 1 | 4.3 | mm | 0.086 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 11.61 | mm | 0.0464 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.55 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.9 deg, position 2 | 4.3 | mm | 0.086 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 19.07 | mm | 0.0763 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.55 | mm | 0.0262 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 12.9 deg, position 3 | 4.3 | mm | 0.086 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
