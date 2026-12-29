# Telephoto lens, 13 elements, 167.3 mm, f/4.4

- lens: US8873162B2/table-4
- source: US8873162B2
- example: Table 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 167.3
- f_number: 4.4
- half_field_deg: 2.25
- wavelength_um: 0.5461
- reading: program

## Description

A telephoto lens by Carl Zeiss Sports Optics GmbH from the patent "Optical system". It has 13
elements with spherical surfaces only. The focal length is 167.3 mm at f/4.4, with a half field of
2.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 193.452 | 8.8 | 1.48915 / 70.2 | element 1 |
| 2 | -461.963 | 0.3 | air |  |
| 3 | 133.33 | 13.8 | 1.49845 / 81.1 | element 2 |
| 4 | -203.627 | 1.3 | air |  |
| 5 | -199.963 | 4.3 | 1.61669 / 44 | element 3 |
| 6 | 199.963 | 89.054 | air |  |
| 7 | 172.546 | 8.4 | 1.62409 / 33.5 | element 4 |
| 8 | -60.561 | 2.4 | 1.61669 / 44 | element 5 |
| 9 | 76.744 | 35.773 | air |  |
| 10 | 8008.43 | 2.3 | 1.48915 / 70.2 | element 6 |
| 11 | 97.756 | 5 | air |  |
| 12 | -107.668 | 2 | 1.73234 / 54.4 | element 7 |
| 13 | 68.366 | 5 | 1.81264 / 25.2 | element 8 |
| 14 | 346.508 | 101.408 | air |  |
| 15 | 116.707 | 5 | 1.59143 / 60.6 | element 9 |
| 16 | -150.657 | 6 | air |  |
| 17 | -45.364 | 3.5 | 1.76167 / 27.3 | element 10 |
| 18 | -59.427 | 0.5 | air |  |
| 19 | 65.995 | 5 | 1.62033 / 63 | element 11 |
| 20 | -202.293 | 0.5 | air |  |
| 21 | 54.889 | 5.5 | 1.62033 / 63 | element 12 |
| 22 | -223.543 | 2 | 1.61669 / 44 | element 13 |
| 23 | 31.631 | 9.961 | air |  |
| 24 | infinity | 107.254 | 1.57125 / 55.7 |  |
| 25 | infinity | 31.994 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 167.3 | mm | 0.669 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  wavelength.
