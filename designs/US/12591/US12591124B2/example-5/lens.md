# Microscope tube lens, 7 elements, 200 mm, f/5.714

- lens: US12591124B2/example-5
- source: US12591124B2
- example: Example 5, TABLE-US-00005 in text.md
- type: microscope tube lens
- elements: 7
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
device, and image formation lens". It has 7 elements with spherical surfaces only. The focal length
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
| 2 | 231.728 | 10 | 1.456 / 91.36 | element 1 |
| 3 | -87.077 | 4 | 1.6228 / 57.1 | element 2 |
| 4 | 463.433 | 4.35 | air |  |
| 5 | 530.86 | 5 | 1.5168 / 64.14 | element 3 |
| 6 | 72.31 | 11 | 1.4978 / 82.57 | element 4 |
| 7 | -231.728 | 93 | air |  |
| 8 | 153.222 | 10 | 1.6477 / 33.73 | element 5 |
| 9 | -273.21 | 20 | air |  |
| 10 | 66.741 | 18 | 1.5891 / 61.22 | element 6 |
| 11 | -201.935 | 17 | 1.738 / 32.33 | element 7 |
| 12 | 38.634 | 80.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 12.5 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
