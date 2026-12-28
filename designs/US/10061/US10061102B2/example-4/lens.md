# Camera lens, 11 elements, 34.955 mm, f/1.75

- lens: US10061102B2/example-4
- source: US10061102B2
- example: Example 4, TABLE-US-00007 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.955
- f_number: 1.75
- half_field_deg: 13.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements with spherical surfaces only. The focal length is 34.955 mm at f/1.75, with a half field
of 13.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -395.61328 | 3.5 | 1.757 / 47.82 | element 1 |
| 2 | -74.63568 | 0.1 | air |  |
| 3 | -182.39581 | 1 | 1.59551 / 39.24 | element 2 |
| 4 | 23.10826 | 4.118 | air |  |
| 5 | 26.8084 | 4.116 | 1.8061 / 33.27 | element 3 |
| 6 | -322.0427 | 9.028 | air |  |
| 7 | infinity | 2.433 | air | stop |
| 8 | -28.41721 | 0.75 | 1.7552 / 27.51 | element 4 |
| 9 | 59.99152 | 3.556 | air |  |
| 10 | -15.4263 | 1 | 2.00069 / 25.46 | element 5 |
| 11 | 2103.93336 | 5.996 | 1.64 / 60.08 | element 6 |
| 12 | -18.95009 | 0.1 | air |  |
| 13 | -260.03809 | 5.069 | 2.00069 / 25.46 | element 7 |
| 14 | -27.80909 | 6.543 | air |  |
| 15 | 30.64804 | 7.035 | 1.497 / 81.61 | element 8 |
| 16 | -41.18787 | 0.75 | 1.79952 / 42.22 | element 9 |
| 17 | -336.53718 | 17.934 | air |  |
| 18 | 41.63566 | 2.242 | 1.8061 / 33.27 | element 10 |
| 19 | 17.98896 | 6.005 | 1.497 / 81.54 | element 11 |
| 20 | -136.2433 | 7 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 15.313 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.955 | mm | 0.14 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
