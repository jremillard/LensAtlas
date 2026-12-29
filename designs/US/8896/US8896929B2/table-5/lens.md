# Zoom lens, 16 elements, 1 to 1.6 mm, f/2 to 2.54

- lens: US8896929B2/table-5
- source: US8896929B2
- example: Table 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.6
- f_number: 2 to 2.54
- half_field_deg: 11.25 to 7.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 16 elements with spherical surfaces only. The focal length is 1 to 1.6 mm at
f/2 to 2.54, with a half field of 11.25 to 7.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d14 | d17 | d19 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 11.25 | 0.6351 | 0.0203 | 0.1672 | 0.1637 | 0.0041 | 0.000038 |
| 2 | 1.265 | 2.2 | 8.9 | 0.3014 | 0.078 | 0.1463 | 0.1734 | 0.2913 | -0.000023 |
| 3 | 1.6 | 2.54 | 7.05 | 0.002 | 0.1106 | 0.0295 | 0.2245 | 0.6239 | -0.000003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0995 | 0.1063 | 1.71299 / 53.87 | element 1 |
| 2 | 13.7838 | 0.0281 | air |  |
| 3 | 1.5892 | 0.0339 | 1.497 / 81.54 | element 2 |
| 4 | 1.0084 | 0.0694 | air |  |
| 5 | -16.8695 | 0.0305 | 1.8061 / 40.92 | element 3 |
| 6 | 0.9069 | 0.1093 | air |  |
| 7 | -1.176 | 0.0272 | 1.8061 / 40.92 | element 4 |
| 8 | 1.9894 | 0.0745 | 1.84666 / 23.78 | element 5 |
| 9 | -2.2174 | d9 | air |  |
| 10 | 2.3452 | 0.034 | 1.497 / 81.54 | element 6 |
| 11 | 1.4579 | 0.0905 | 1.58913 / 61.14 | element 7 |
| 12 | -3.622 | 0.0027 | air |  |
| 13 | 0.9928 | 0.0714 | 1.71299 / 53.87 | element 8 |
| 14 | 3.0752 | d14 | air |  |
| 15 | 0.9219 | 0.1244 | 1.58913 / 61.14 | element 9 |
| 16 | -5.0856 | 0.0271 | 1.80518 / 25.42 | element 10 |
| 17 | 1.2344 | d17 | air |  |
| 18 | 0.5563 | 0.0733 | 1.63854 / 55.38 | element 11 |
| 19 | 1.4131 | d19 | air |  |
| 20 | 0.6055 | 0.0203 | 1.62004 / 36.26 | element 12 |
| 21 | 0.2627 | 0.3847 | air |  |
| 22 | -0.306 | 0.0238 | 1.51742 / 52.43 | element 13 |
| 23 | 0.5606 | 0.16 | 1.497 / 81.54 | element 14 |
| 24 | -0.6692 | 0.0027 | air |  |
| 25 | -3.304 | 0.1297 | 1.63854 / 55.38 | element 15 |
| 26 | -0.5018 | d26 | air |  |
| 27 | 1.3974 | 0.0594 | 1.63854 / 55.38 | element 16 |
| 28 | -5.5125 | 0.2658 | air |  |
| 29 | infinity | 0.4055 | 1.51633 / 64.14 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.533 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 1.265 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.533 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 1.6 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.533 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
