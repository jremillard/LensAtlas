# Microscope tube lens, 6 elements, 200 mm, f/5.714

- lens: US12591124B2/example-2
- source: US12591124B2
- example: Example 2, TABLE-US-00002 in text.md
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
| 1 | infinity | 130 | air | stop |
| 2 | 1828.1 | 14 | 1.4978 / 82.57 | element 1 |
| 3 | -66.7 | 18 | 1.67 / 47.14 | element 2 |
| 4 | -1762.8 | 14 | air |  |
| 5 | 139.8 | 19 | 1.5691 / 71.31 | element 3 |
| 6 | -384.9 | 23 | air |  |
| 7 | 219.5 | 20 | 1.7552 / 27.57 | element 4 |
| 8 | -438.5 | 0.5 | air |  |
| 9 | 80.2 | 19 | 1.4978 / 82.57 | element 5 |
| 10 | -118.8 | 20 | 1.6541 / 39.68 | element 6 |
| 11 | 42.7 | 103.01 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 12.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
