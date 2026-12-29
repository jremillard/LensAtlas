# Microscope tube lens, 6 elements, 200 mm, f/5.714

- lens: US12591124B2/example-3
- source: US12591124B2
- example: Example 3, TABLE-US-00003 in text.md
- type: microscope tube lens
- elements: 6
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
device, and image formation lens". It has 6 elements with spherical surfaces only. The focal length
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
| 1 | infinity | 160 | air | stop |
| 2 | 119.6 | 14 | 1.4978 / 82.57 | element 1 |
| 3 | -87.8 | 7 | 1.6074 / 56.74 | element 2 |
| 4 | 83.68 | 9.5 | air |  |
| 5 | 92.19 | 14 | 1.4978 / 82.57 | element 3 |
| 6 | -665.19 | 44 | air |  |
| 7 | 227.2 | 12 | 1.6477 / 33.73 | element 4 |
| 8 | -235.4 | 0.5 | air |  |
| 9 | 57.79 | 19 | 1.4978 / 82.57 | element 5 |
| 10 | 1369.4 | 18 | 1.673 / 38.15 | element 6 |
| 11 | 36.76 | 101.44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 12.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
