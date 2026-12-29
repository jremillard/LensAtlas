# Microscope tube lens, 8 elements, 200 mm, f/5.714

- lens: US12591124B2/example-6
- source: US12591124B2
- example: Example 6, TABLE-US-00006 in text.md
- type: microscope tube lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: 5.714
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by NIKON CORPORATION from the patent "Microscope optical system, microscope
device, and image formation lens". It has 8 elements with spherical surfaces only. The focal length
is 200 mm at f/5.71.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1. It is the exit pupil of the microscope objective in front of the lens.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 170 | air | stop |
| 2 | 408.401 | 7 | 1.456 / 91.36 | element 1 |
| 3 | -84.103 | 2 | 1.6134 / 44.27 | element 2 |
| 4 | 68.057 | 9 | 1.575 / 41.51 | element 3 |
| 5 | -181.483 | 100 | air |  |
| 6 | 98.58 | 6 | 1.456 / 91.36 | element 4 |
| 7 | 166.731 | 5 | 1.6134 / 44.27 | element 5 |
| 8 | 113.691 | 9 | 1.456 / 91.36 | element 6 |
| 9 | -256.75 | 11.72 | air |  |
| 10 | 64.312 | 15 | 1.4978 / 82.57 | element 7 |
| 11 | 52.888 | 15.2 | 1.738 / 32.33 | element 8 |
| 12 | 33.548 | 83.96 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 12.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
