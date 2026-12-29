# Zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 2.86

- lens: US8896929B2/table-10
- source: US8896929B2
- example: Table 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.2 to 2.86
- half_field_deg: 12.55 to 7.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.2 to 2.86, with a half field of 12.55 to 7.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d9 | d14 | d16 | d18 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.2 | 12.55 | 0.5397 | 0.0742 | 0.0438 | 0.1426 | 0.0221 | 0.000163 |
| 2 | 1.304 | 2.53 | 9.6 | 0.2688 | 0.0902 | 0.1092 | 0.2056 | 0.1486 | 0.000172 |
| 3 | 1.7 | 2.86 | 7.35 | 0.0234 | 0.1961 | 0.2644 | 0.2367 | 0.1017 | 0.000336 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.9343 | 0.0929 | 1.72342 / 37.95 | element 1 |
| 2 | infinity | 0.3878 | air |  |
| 3 | 10.0481 | 0.0357 | 1.51633 / 64.14 | element 2 |
| 4 | 0.6784 | 0.0732 | air |  |
| 5 | -2.9313 | 0.0532 | 1.63854 / 55.38 | element 3 |
| 6 | -1.3293 | 0.0794 | air |  |
| 7 | -0.8714 | 0.0359 | 1.65412 / 39.68 | element 4 |
| 8 | 0.9599 | 0.0715 | 1.72825 / 28.46 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | 1.5323 | 0.0288 | 1.74 / 28.3 | element 6 |
| 11 | 0.6099 | 0.1082 | 1.497 / 81.54 | element 7 |
| 12 | -4.1877 | 0.0028 | air |  |
| 13 | 0.8022 | 0.1036 | 1.6968 / 55.53 | element 8 |
| 14 | -3.1732 | d14 | air |  |
| 15 | 0.7869 | 0.0572 | 1.53172 / 48.84 | element 9 |
| 16 | 0.4302 | d16 | air |  |
| 17 | 0.4209 | 0.1141 | 1.62041 / 60.29 | element 10 |
| 18 | 0.4944 | d18 | air |  |
| 19 | -0.5303 | 0.0243 | 1.65844 / 50.88 | element 11 |
| 20 | 0.6895 | 0.0698 | air |  |
| 21 | 0.979 | 0.1066 | 1.717 / 47.92 | element 12 |
| 22 | -0.532 | 0.1984 | air |  |
| 23 | -0.4168 | 0.0273 | 1.53172 / 48.84 | element 13 |
| 24 | 0.4867 | 0.2098 | 1.497 / 81.54 | element 14 |
| 25 | -0.7239 | d25 | air |  |
| 26 | 1.2051 | 0.0821 | 1.7725 / 49.6 | element 15 |
| 27 | -3.7984 | 0.2966 | air |  |
| 28 | infinity | 0.4286 | 1.51633 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.579 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.579 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.579 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
