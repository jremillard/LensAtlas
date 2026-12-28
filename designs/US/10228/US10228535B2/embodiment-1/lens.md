# Infrared lens, 6 elements, 1.8 mm, f/1.5

- lens: US10228535B2/embodiment-1
- source: US10228535B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.8
- f_number: 1.5
- half_field_deg: 65
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 6 elements with spherical surfaces only. The
focal length is 1.8 mm at f/1.5, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.518 | 0.8 | 2.051 / 17 | element 1 |
| 2 | 3.118 | 2.837 | air |  |
| 3 | 5.365 | 0.8 | 1.654 / 32.2 | element 2 |
| 4 | 2.777 | 0.8 | air |  |
| 5 | 7.943 | 2.256 | 2.051 / 17 | element 3 |
| 6 | -11.533 | 0.16 | air |  |
| 7 | -5.895 | 3.083 | 2.051 / 17 | element 4 |
| 8 | -5.484 | -0.063 | air |  |
| 9 | infinity | 0.163 | air | stop |
| 10 | 8.73 | 3.833 | 2.051 / 17 | element 5 |
| 11 | -6.58 | 0.286 | air |  |
| 12 | -3.707 | 1.446 | 1.816 / 23.8 | element 6 |
| 13 | -6.216 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.508 / 64.2 |  |
| 15 | infinity | 1.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.03 | mm | 0.0802 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.76 | mm | 0.0381 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.44 | mm | 0.124 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.09 | mm | 0.0327 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.19 | mm | 0.122 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
