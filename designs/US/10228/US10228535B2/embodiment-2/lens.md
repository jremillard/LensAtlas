# Infrared lens, 6 elements, 1.9 mm, f/1.6

- lens: US10228535B2/embodiment-2
- source: US10228535B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.9
- f_number: 1.6
- half_field_deg: 65.1
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens assembly,
image capturing unit and electronic device". It has 6 elements with spherical surfaces only. The
focal length is 1.9 mm at f/1.6, with a half field of 65.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.817 | 0.8 | 1.818 / 23.8 | element 1 |
| 2 | 2.75 | 2.53 | air |  |
| 3 | 4.858 | 0.8 | 1.818 / 23.8 | element 2 |
| 4 | 2.852 | 0.573 | air |  |
| 5 | 6.068 | 2.124 | 1.818 / 23.8 | element 3 |
| 6 | -16.9 | 0.133 | air |  |
| 7 | -7.843 | 3.17 | 1.818 / 23.8 | element 4 |
| 8 | -4.452 | -0.159 | air |  |
| 9 | infinity | 0.509 | air | stop |
| 10 | 6.376 | 2.253 | 1.818 / 23.8 | element 5 |
| 11 | -6.655 | 0.182 | air |  |
| 12 | -4.528 | 3.468 | 1.818 / 23.8 | element 6 |
| 13 | -8.443 | 0.5 | air |  |
| 14 | infinity | 0.4 | 1.509 / 64.2 |  |
| 15 | infinity | 1.217 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.82 | mm | 0.0306 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.29 | mm | 0.0823 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.7 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.87 | mm | 0.071 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.32 | mm | 0.0346 | printed | TABLE-US-00002 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -19.85 | mm | 0.159 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
