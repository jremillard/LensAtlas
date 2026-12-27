# Zoom lens, 16 elements, 18.5 to 131 mm, f/3.4

- lens: US7280286B2/example-2
- source: US7280286B2
- example: Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5 to 131
- f_number: 3.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements with
spherical surfaces only. The focal length is 18.5 to 131 mm at f/3.4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d22 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5 | 3.4 | not given | 2.33 | 21.84 | 2 | 12.61 | 38.00115 |
| 2 | 50 | 3.4 | not given | 22.88 | 9.49 | 9.32 | 5.29 | 54.751988 |
| 3 | 131 | 3.4 | not given | 43.72 | 2.5 | 13.16 | 1.44 | 67.32214 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.7445 | 1.8 | 1.79504 / 28.7 | element 1 |
| 2 | 54.8901 | 8.5 | 1.5168 / 64.1 | element 2 |
| 3 | -351.9146 | 0.1 | air |  |
| 4 | 51.1752 | 5 | 1.62041 / 60.3 | element 3 |
| 5 | 265.7581 | d5 | air |  |
| 6 | 465.5981 | 0.05 | 1.55389 / 38.1 | element 4 |
| 7 | 202.4604 | 1.2 | 1.7725 / 49.6 | element 5 |
| 8 | 13.0304 | 5.16 | air |  |
| 9 | -44.9502 | 0.9 | 1.7725 / 49.6 | element 6 |
| 10 | 28.6849 | 0.1 | air |  |
| 11 | 23.2925 | 4.3 | 1.80518 / 25.4 | element 7 |
| 12 | -48.8852 | 0.82 | air |  |
| 13 | -24.6443 | 0.8 | 1.7725 / 49.6 | element 8 |
| 14 | -58.908 | d14 | air |  |
| 15 | 30.748 | 2.8 | 1.497 / 81.6 | element 9 |
| 16 | -28.0738 | 0.1 | air |  |
| 17 | 25.354 | 3.2 | 1.5168 / 64.1 | element 10 |
| 18 | -20.5151 | 0.8 | 1.8044 / 39.6 | element 11 |
| 19 | 178.1239 | d19 | air |  |
| 20 | -41.2566 | 0.8 | 1.7725 / 49.6 | element 12 |
| 21 | 25.9668 | 2.6 | 1.71736 / 29.5 | element 13 |
| 22 | 240.8079 | d22 | air |  |
| 23 | -537.9133 | 4.4 | 1.497 / 81.6 | element 14 |
| 24 | -19.7323 | 0.1 | air |  |
| 25 | 57.5672 | 4 | 1.62041 / 60.3 | element 15 |
| 26 | -70.8073 | 2.22 | air |  |
| 27 | -21.8481 | 1.1 | 1.80518 / 25.4 | element 16 |
| 28 | -44.0583 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5 | mm | 0.074 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
