# Telephoto lens, 7 elements, 31.3 mm, f/2.2

- lens: US11042013B2/example-5
- source: US11042013B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.3
- f_number: 2.2
- half_field_deg: 11.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by RICOH COMPANY, LTD. from the patent "Projection optical system and image
projection device". It has 7 elements with spherical surfaces only. The focal length is 31.3 mm at
f/2.2, with a half field of 11.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 303 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.6 degrees.
- Image plane: the last thickness is the calculated paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -500 | 6 | 1.8044 / 39.59 | element 1 |
| 2 | -55.42 | 11.58 | air |  |
| 3 | -21.67 | 9.5 | 1.51633 / 64.14 | element 2 |
| 4 | 7232.91 | 0.8 | air |  |
| 5 | infinity | 1.62 | air | stop |
| 6 | -25.67 | 2.87 | 1.54814 / 45.78 | element 3 |
| 7 | 21.08 | 2.25 | air |  |
| 8 | 29.89 | 7.78 | 1.6516 / 58.55 | element 4 |
| 9 | -22.33 | 8.79 | air |  |
| 10 | 28.32 | 8 | 1.64 / 60.08 | element 5 |
| 11 | -32.4 | 1.09 | air |  |
| 12 | -24.53 | 9.5 | 1.6727 / 32.1 | element 6 |
| 13 | 21.61 | 4.22 | air |  |
| 14 | 34.87 | 7.11 | 1.804 / 46.58 | element 7 |
| 15 | -49.15 | 1.39 | air |  |
| 16 | infinity | 20 | 1.58913 / 61.14 |  |
| 17 | infinity | 6 | air |  |
| 18 | infinity | 1.1 | 1.51823 / 58.9 |  |
| 19 | infinity | 3.95 | air |  |
| 20 | infinity | 0.041122 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.3 | mm | 0.125 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: distance to the image,
  object distance.
