# Telephoto lens, 8 elements, 31 mm, f/2.2

- lens: US11042013B2/example-4
- source: US11042013B2
- example: Example 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31
- f_number: 2.2
- half_field_deg: 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH COMPANY, LTD. from the patent "Projection optical system and image
projection device". It has 8 elements with spherical surfaces only. The focal length is 31 mm at
f/2.2, with a half field of 11.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.7 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -340 | 6 | 1.804 / 46.58 | element 1 |
| 2 | -62.37 | 0.7 | air |  |
| 3 | 20.82 | 4.66 | 1.804 / 46.58 | element 2 |
| 4 | 75.99 | 3.54 | air |  |
| 5 | -77.02 | 1.2 | 1.59551 / 39.24 | element 3 |
| 6 | 10.8 | 4.39 | air |  |
| 7 | infinity | 2.92 | air | stop |
| 8 | -29.88 | 4.5 | 1.56732 / 42.82 | element 4 |
| 9 | 83.42 | 1.21 | air |  |
| 10 | 1541.69 | 8 | 1.691 / 54.82 | element 5 |
| 11 | -21.44 | 2.2 | air |  |
| 12 | 29.66 | 5.25 | 1.603 / 65.44 | element 6 |
| 13 | -22.26 | 0.92 | air |  |
| 14 | -21.38 | 1.5 | 1.62004 / 36.26 | element 7 |
| 15 | 21.05 | 4.31 | air |  |
| 16 | 35.82 | 5.81 | 1.713 / 53.87 | element 8 |
| 17 | -33.32 | 1.37 | air |  |
| 18 | infinity | 20 | 1.58913 / 61.14 |  |
| 19 | infinity | 6 | air |  |
| 20 | infinity | 1.1 | 1.51823 / 58.9 |  |
| 21 | infinity | 3.95 | air |  |
| 22 | infinity | 0.049034 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
