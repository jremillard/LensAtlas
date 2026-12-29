# Zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.56

- lens: US8964301B2/example-3
- source: US8964301B2
- example: Example 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 1 to 1.29
- f_number: 2 to 2.56
- half_field_deg: 39 to 31.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens for projection and projection-type
display apparatus". It has 15 elements with spherical surfaces only. The focal length is 1 to 1.29
mm at f/2 to 2.56, with a half field of 39 to 31.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 124.547 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is the calculated paraxial image of the object.

| position | focal length | F-number | half field (deg) | d11 | d15 | d17 | d26 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 39 | 0.779 | 2.986 | 0.356 | 0.039 | 0.000126 |
| 2 | 1.19 | 2.38 | 34 | 0.324 | 2.453 | 1.132 | 0.252 | -0.000858 |
| 3 | 1.29 | 2.56 | 31.8 | 0.158 | 2.154 | 1.507 | 0.342 | -0.000875 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.05 | 0.574 | 1.7725 / 49.6 | element 1 |
| 2 | 10.945 | 0.01 | air |  |
| 3 | 3.066 | 0.114 | 1.7725 / 49.6 | element 2 |
| 4 | 1.576 | 0.551 | air |  |
| 5 | 5.62 | 0.109 | 1.7725 / 49.6 | element 3 |
| 6 | 1.974 | 0.495 | air |  |
| 7 | -4.737 | 0.088 | 1.8467 / 23.78 | element 4 |
| 8 | 4.142 | 0.823 | air |  |
| 9 | -2.202 | 0.099 | 1.6385 / 55.38 | element 5 |
| 10 | 15.57 | 0.565 | 1.5174 / 52.43 | element 6 |
| 11 | -2.089 | d11 | air |  |
| 12 | -347.233 | 0.241 | 1.834 / 37.16 | element 7 |
| 13 | -6.021 | 0.01 | air |  |
| 14 | 4.294 | 0.261 | 1.804 / 46.57 | element 8 |
| 15 | 27.882 | d15 | air |  |
| 16 | 6.224 | 0.155 | 1.497 / 81.54 | element 9 |
| 17 | -6.651 | d17 | air |  |
| 18 | 2.441 | 0.242 | 1.5955 / 39.24 | element 10 |
| 19 | 1.526 | 0.141 | air |  |
| 20 | 17.73 | 0.165 | 1.5891 / 61.14 | element 11 |
| 21 | -3.879 | 0.12 | air |  |
| 22 | -1.335 | 0.07 | 1.8061 / 33.27 | element 12 |
| 23 | 2.911 | 0.396 | 1.497 / 81.54 | element 13 |
| 24 | -1.953 | 0.12 | air |  |
| 25 | 7.353 | 0.498 | 1.4875 / 70.23 | element 14 |
| 26 | -1.829 | d26 | air |  |
| 27 | 4.182 | 0.372 | 1.5163 / 64.14 | element 15 |
| 28 | -5.187 | 0.909 | air |  |
| 29 | infinity | 1.558 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 1.94 | mm | 0.00776 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 1.19 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 1.94 | mm | 0.00776 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 1.29 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.94 | mm | 0.00776 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field,
  thicknesses, distance to the image, object distance.
- **Doubtful values** `bf_1` (calculated 1.92842), `bf_2` (calculated 1.92417), `bf_3` (calculated
  1.9222): spaces from the focusing table used; with the zoom-table spaces the printed Bf follows.
