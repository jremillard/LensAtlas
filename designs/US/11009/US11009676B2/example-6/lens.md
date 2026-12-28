# Telephoto lens, 11 elements, 73.508 mm, f/2.87

- lens: US11009676B2/example-6
- source: US11009676B2
- example: Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 73.508
- f_number: 2.87
- half_field_deg: 7.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 73.508 mm at f/2.87, with a half
field of 7.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.13544 | 2.16 | 1.5168 / 64.2 | element 1 |
| 2 | 179.04208 | 0.2 | air |  |
| 3 | 46.96191 | 3.104 | 1.48749 / 70.24 | element 2 |
| 4 | 150.89626 | 8.667 | air |  |
| 5 | 23.89978 | 5.74 | 1.59522 / 67.73 | element 3 |
| 6 | -63.16465 | 0.8 | 1.5168 / 64.2 | element 4 |
| 7 | 16.22957 | 4.21 | air |  |
| 8 | infinity | 10.457 | air | stop |
| 9 | -18.84784 | 0.81 | 1.54814 / 45.78 | element 5 |
| 10 | 27.45218 | 6.814 | 1.59522 / 67.73 | element 6 |
| 11 | -28.03959 | 0.2 | air |  |
| 12 | -500.88226 | 3.064 | 1.48749 / 70.24 | element 7 |
| 13 | -53.29564 | 6.011 | air |  |
| 14 | -606.8346 | 3.069 | 1.48749 / 70.24 | element 8 |
| 15 | -54.36419 | 1.806 | air |  |
| 16 | -274.92257 | 5.047 | 1.84666 / 23.78 | element 9 |
| 17 | 36.72507 | 7.24 | air |  |
| 18 | 39.45725 | 5.512 | 1.76182 / 26.52 | element 10 |
| 19 | -64.14717 | 12.15 | air |  |
| 20 | -33.51306 | 1 | 1.60342 / 38.03 | element 11 |
| 21 | 2655633.20542 | 5 | air |  |
| 22 | infinity | 1 | 1.51633 / 64.14 |  |
| 23 | infinity | 6.338 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 73.508 | mm | 0.294 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
