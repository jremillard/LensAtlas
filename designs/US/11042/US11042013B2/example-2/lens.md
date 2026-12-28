# Telephoto lens, 9 elements, 34.4 mm, f/2.2

- lens: US11042013B2/example-2
- source: US11042013B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 34.4
- f_number: 2.2
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH COMPANY, LTD. from the patent "Projection optical system and image
projection device". It has 9 elements with spherical surfaces only. The focal length is 34.4 mm at
f/2.2, with a half field of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -550 | 3 | 1.8061 / 33.27 | element 1 |
| 2 | -57.17 | 0.7 | air |  |
| 3 | 39.84 | 9.5 | 1.804 / 46.58 | element 2 |
| 4 | 78.19 | 3.89 | air |  |
| 5 | -30.36 | 4.5 | 1.59551 / 39.24 | element 3 |
| 6 | 28.09 | 1.39 | air |  |
| 7 | infinity | 2.95 | air | stop |
| 8 | -28.09 | 4.5 | 1.59551 / 39.24 | element 4 |
| 9 | 30.36 | 2.17 | air |  |
| 10 | 29.06 | 4.76 | 1.6516 / 58.55 | element 5 |
| 11 | -29.71 | 2.02 | air |  |
| 12 | 29.06 | 4.76 | 1.6516 / 58.55 | element 6 |
| 13 | -29.71 | 1.79 | air |  |
| 14 | -20.2 | 1.65 | 1.5927 / 35.31 | element 7 |
| 15 | 20.2 | 4 | air |  |
| 16 | 38.51 | 8.4 | 1.603 / 65.44 | element 8 |
| 17 | -38.51 | 0.7 | air |  |
| 18 | 57.17 | 3 | 1.8061 / 33.27 | element 9 |
| 19 | 555 | 1.73 | air |  |
| 20 | infinity | 20 | 1.58913 / 61.14 |  |
| 21 | infinity | 6 | air |  |
| 22 | infinity | 1.1 | 1.51823 / 58.9 |  |
| 23 | infinity | 3.95 | air |  |
| 24 | infinity | 0.031491 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.4 | mm | 0.138 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
