# Telephoto lens, 4 elements, 9.76 mm, f/2.8

- lens: US9753254B2/embodiment-4
- source: US9753254B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.76
- f_number: 2.8
- half_field_deg: 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements with spherical surfaces only. The focal
length is 9.76 mm at f/2.8, with a half field of 11.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.949 | 1.763 | 1.544 / 55.9 | element 1 |
| 2 | -7.409 | 0.147 | air |  |
| 3 | infinity | 0.205 | air | stop |
| 4 | -2.194 | 0.25 | 1.639 / 23.5 | element 2 |
| 5 | 9.217 | 2.345 | air |  |
| 6 | -8.927 | 0.709 | 1.639 / 23.5 | element 3 |
| 7 | -1.991 | 0.05 | air |  |
| 8 | -3.383 | 0.25 | 1.544 / 55.9 | element 4 |
| 9 | 2.218 | 0.42 | air |  |
| 10 | infinity | 0.5 | 1.517 / 64.2 |  |
| 11 | infinity | 0.856 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.76 | mm | 0.039 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.75 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.42 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
