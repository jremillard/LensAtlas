# Zoom lens, 14 elements, 1 to 1.7 mm, f/2.21 to 2.83

- lens: US8896929B2/example-1
- source: US8896929B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 2.21 to 2.83
- half_field_deg: 20.25 to 12.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Projection zoom lens and projection type
display device". It has 14 elements with spherical surfaces only. The focal length is 1 to 1.7 mm at
f/2.21 to 2.83, with a half field of 20.25 to 12.2 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2.21 | 20.25 | 1.0148 | 0.2295 | 0.5801 | 0.0719 | 0.021 | 0.000414 |
| 2 | 1.304 | 2.49 | 15.8 | 0.5881 | 0.2577 | 0.5312 | 0.1674 | 0.3729 | 0.000453 |
| 3 | 1.7 | 2.83 | 12.2 | 0.2808 | 0.3475 | 0.328 | 0.2569 | 0.7041 | 0.000512 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6369 | 0.2297 | 1.78472 / 25.68 | element 1 |
| 2 | 9.3362 | 0.0741 | air |  |
| 3 | 2.491 | 0.0532 | 1.71299 / 53.87 | element 2 |
| 4 | 0.9064 | 0.2772 | air |  |
| 5 | -2.6007 | 0.0473 | 1.72342 / 37.95 | element 3 |
| 6 | 1.9818 | d6 | air |  |
| 7 | 4.7323 | 0.0711 | 1.76182 / 26.52 | element 4 |
| 8 | 0.7858 | 0.2968 | 1.72916 / 54.68 | element 5 |
| 9 | -2.5244 | 0.0047 | air |  |
| 10 | 1.0803 | 0.1185 | 1.834 / 37.16 | element 6 |
| 11 | 3.9981 | d11 | air |  |
| 12 | 7.6369 | 0.1677 | 1.7552 / 27.51 | element 7 |
| 13 | -0.6036 | 0.0331 | 1.7495 / 35.33 | element 8 |
| 14 | 1.0257 | d14 | air |  |
| 15 | 1.1516 | 0.09 | 1.58913 / 61.14 | element 9 |
| 16 | -2.3091 | d16 | air |  |
| 17 | -2.2055 | 0.0284 | 1.51633 / 64.14 | element 10 |
| 18 | 0.879 | 0.1674 | air |  |
| 19 | -0.4928 | 0.0333 | 1.62004 / 36.26 | element 11 |
| 20 | 1.7523 | 0.2153 | 1.497 / 81.54 | element 12 |
| 21 | -0.6534 | 0.0051 | air |  |
| 22 | 3.0336 | 0.1316 | 1.6779 / 55.34 | element 13 |
| 23 | -1.8523 | d23 | air |  |
| 24 | 1.9033 | 0.1266 | 1.71299 / 53.87 | element 14 |
| 25 | -4.837 | 0.4739 | air |  |
| 26 | infinity | 0.7102 | 1.5168 / 64.2 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 0.942 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 1.304 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 0.942 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 0.942 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
