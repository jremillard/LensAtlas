# Camera lens, 14 elements, 1 mm, f/1.9

- lens: US9164261B2/example-4
- source: US9164261B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging apparatus".
It has 14 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half
field of 44.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.920064 | 0.4627 | 1.59551 / 39.24 | element 1 |
| 2 | 7.618538 | 0.0083 | air |  |
| 3 | 2.027837 | 0.0999 | 1.58913 / 61.14 | element 2 |
| 4 | 1.2074 | 0.4094 | air |  |
| 5 | 5.588599 | 0.0788 | 1.84666 / 23.78 | element 3 |
| 6 | 1.13335 | 0.473 | air |  |
| 7 | -2.822154 | 1.2088 | 1.48749 / 70.23 | element 4 |
| 8 | -1.985425 | 0.011 | air |  |
| 9 | 1.89277 | 0.0719 | 1.58313 / 59.38 | element 5 |
| 10 | 1.079113 | 0.1522 | air |  |
| 11 | 2.679099 | 0.7939 | 1.72825 / 28.46 | element 6 |
| 12 | 52.85015 | 0.2274 | air |  |
| 13 | infinity | 0.2365 | air | stop |
| 14 | -2.26444 | 0.0863 | 1.804 / 46.57 | element 7 |
| 15 | 1.433702 | 0.5781 | 1.65412 / 39.68 | element 8 |
| 16 | -2.043813 | 0.0105 | air |  |
| 17 | 2.159277 | 0.4727 | 1.497 / 81.54 | element 9 |
| 18 | -1.896817 | 0.1653 | air |  |
| 19 | 1.98553 | 0.4467 | 1.497 / 81.54 | element 10 |
| 20 | -1.388557 | 0.0552 | 1.804 / 46.57 | element 11 |
| 21 | -3.147575 | 0.1154 | air |  |
| 22 | -104.787839 | 0.0621 | 1.6398 / 34.46 | element 12 |
| 23 | 1.093986 | 0.1719 | air |  |
| 24 | 1.983428 | 0.5685 | 1.58913 / 61.14 | element 13 |
| 25 | -0.951036 | 0.0621 | 1.72825 / 28.46 | element 14 |
| 26 | -6.017448 | 0.2628 | air |  |
| 27 | infinity | 0.1188 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.9329 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
