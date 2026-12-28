# Telephoto lens, 9 elements, 48.512 mm, f/2.44

- lens: US11009676B2/example-4
- source: US11009676B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.512
- f_number: 2.44
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 9 elements with spherical surfaces only. The focal length is 48.512 mm at f/2.44, with a half
field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.58357 | 4.283 | 1.7725 / 49.6 | element 1 |
| 2 | 177.00608 | 0.2 | air |  |
| 3 | 17.68049 | 4.135 | 1.618 / 63.33 | element 2 |
| 4 | 139.41731 | 0.81 | 1.58144 / 40.75 | element 3 |
| 5 | 12.64057 | 3.96 | air |  |
| 6 | infinity | 6.622 | air | stop |
| 7 | -18.91744 | 0.81 | 1.60342 / 38.03 | element 4 |
| 8 | 21.15389 | 5.846 | 1.618 / 63.33 | element 5 |
| 9 | -26.7295 | 0.2 | air |  |
| 10 | 364.10127 | 2.871 | 1.85026 / 32.27 | element 6 |
| 11 | -57.09427 | 0.1 | air |  |
| 12 | -96.19095 | 1 | 1.51742 / 52.43 | element 7 |
| 13 | 24.56826 | 8.855 | air |  |
| 14 | 25.90085 | 6.874 | 1.618 / 63.33 | element 8 |
| 15 | -34.66855 | 5.437 | air |  |
| 16 | -22.50359 | 1 | 1.51742 / 52.43 | element 9 |
| 17 | -3450517.22686 | 5 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 6.356 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.512 | mm | 0.194 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
