# Telephoto lens, 11 elements, 1 mm, f/2.3

- lens: US9201213B2/example-4
- source: US9201213B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 11.3
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.3, with a half field
of 11.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4157367 | 0.02247 | 1.58144 / 40.75 | element 1 |
| 2 | 0.571664 | 0.13749 | air |  |
| 3 | 0.771643 | 0.08987 | 1.8061 / 33.27 | element 2 |
| 4 | 104.4543287 | 0.05616 | air |  |
| 5 | 0.5854917 | 0.17537 | 1.51633 / 64.14 | element 3 |
| 6 | -3.0301381 | 0.06903 | air |  |
| 7 | -4.2381338 | 0.03331 | 1.6668 / 33.05 | element 4 |
| 8 | 0.368551 | 0.14027 | air |  |
| 9 | -0.4211433 | 0.02247 | 1.51633 / 64.14 | element 5 |
| 10 | 0.4023844 | 0.13294 | 1.497 / 81.54 | element 6 |
| 11 | -0.4395653 | 0.02247 | air |  |
| 12 | infinity | 0.1647 | air | stop |
| 13 | 0.5622059 | 0.0674 | 1.497 / 81.54 | element 7 |
| 14 | -3.1912739 | 0.02808 | air |  |
| 15 | 0.70966 | 0.11233 | 1.58913 / 61.14 | element 8 |
| 16 | -0.5024245 | 0.01685 | 1.71736 / 29.52 | element 9 |
| 17 | 0.4414187 | 0.16336 | air |  |
| 18 | 0.9280947 | 0.11789 | 1.80518 / 25.42 | element 10 |
| 19 | -0.6419706 | 0.10331 | air |  |
| 20 | -0.4755105 | 0.01685 | 1.51742 / 52.43 | element 11 |
| 21 | 2.0737815 | 0.05616 | air |  |
| 22 | infinity | 0.02584 | 1.51632 / 64 |  |
| 23 | infinity | 0.22499 | air | to the image |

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
