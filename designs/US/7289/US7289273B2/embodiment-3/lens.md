# Zoom lens, 6 elements, 3.23138 to 8.45392 mm, f/2.8455 to 4.9351

- lens: US7289273B2/embodiment-3
- source: US7289273B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.23138 to 8.45392
- f_number: 2.8455 to 4.9351
- half_field_deg: 37.7 to 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 6 elements and 8 aspheric surfaces. The focal length is 3.23138 to 8.45392
mm at f/2.8455 to 4.9351, with a half field of 37.7 to 14.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d13 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.23138 | 2.8455 | 37.7 | 4.59091 | 0.54016 | 0.51571 | -0.000123 |
| 2 | 5.03143 | 3.5768 | 24.6 | 2.31694 | 2.04018 | 0.49149 | -0.001995 |
| 3 | 8.45392 | 4.9351 | 14.7 | 0.62178 | 4.81213 | 0.51551 | 0.00152 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -66.0069 | 0.4 | 1.60687 / 27.03 | element 1, asphere |
| 2 | 1996.5066 | 0.9 | 1.52542 / 55.78 | element 2, asphere |
| 3 | 4.0125 | d3 | air | asphere |
| 4 | infinity | 0.6563 | air | stop |
| 5 | 2.5696 | 1.3432 | 1.52542 / 55.78 | element 3, asphere |
| 6 | -3.4415 | 0.9845 | air | asphere |
| 7 | -8.1032 | 1.2113 | 1.60687 / 27.03 | element 4 |
| 8 | 3.3418 | d8 | air | asphere |
| 9 | 15.8235 | 0.1 | 1.60687 / 27.03 | element 5 |
| 10 | 6.9465 | 1.1972 | 1.52542 / 55.78 | element 6, asphere |
| 11 | -3.809 | 0.8 | air | asphere |
| 12 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 13 | infinity | d13 | air |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | -1.1328E-02 | 1.524E-03 | -8.1836E-05 |
| 2 | 0 | -2E-02 | 1.8548E-03 | -1.1687E-04 |
| 3 | 0 | -1.621E-02 | 4.5973E-03 | -3.9298E-04 |
| 5 | -3.6735 | 1.5546E-02 | -1.6898E-03 | 0 |
| 6 | 0 | 8.8169E-03 | 7.8395E-04 | -4.7145E-04 |
| 8 | 3.2912 | -1.0175E-02 | 2.1986E-03 | -1.0915E-03 |
| 10 | 0 | -8E-03 | 0 | 0 |
| 11 | -1.8636 | 1.6784E-03 | 2.1725E-04 | -3.6642E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.23138 | mm | 0.0129 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 5.03143 | mm | 0.0201 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 8.45392 | mm | 0.0338 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
