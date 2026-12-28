# Infrared lens, 7 elements, 2.11 mm, f/2.8

- lens: US10241301B2/embodiment-2
- source: US10241301B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.8
- half_field_deg: 62.6
- wavelength_um: 0.845
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing apparatus and electronic device". It has 7 elements with spherical surfaces only. The
focal length is 2.11 mm at f/2.8, with a half field of 62.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.845 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.618 | 0.8 | 1.718 / 54.5 | element 1 |
| 2 | 2.13 | 1.84 | air |  |
| 3 | 3.606 | 1.53 | 1.657 / 32.3 | element 2 |
| 4 | 2.461 | 0.28 | air |  |
| 5 | 9.12 | 1.04 | 1.821 / 23.8 | element 3 |
| 6 | infinity | 0.15 | air |  |
| 7 | infinity | 0.55 | air | stop |
| 8 | infinity | 2.34 | 1.79 / 46.5 | element 4 |
| 9 | -3.817 | 0.4 | air |  |
| 10 | 5.577 | 2.29 | 1.668 / 55.2 | element 5 |
| 11 | -3.59 | 0.01 | 1.503 / 38.8 | element 6 |
| 12 | -3.585 | 0.6 | 1.821 / 23.8 | element 7 |
| 13 | -20.509 | 0.8 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 2.067 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.45 | mm | 0.0276 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.09 | mm | 0.201 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.11 | mm | 0.0889 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.83 | mm | 0.0386 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00002 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.38 | mm | 0.043 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
