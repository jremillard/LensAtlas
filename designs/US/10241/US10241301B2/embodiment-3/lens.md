# Infrared lens, 7 elements, 2.03 mm, f/2.8

- lens: US10241301B2/embodiment-3
- source: US10241301B2
- example: Embodiment 3, TABLE-US-00004 in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.8
- half_field_deg: 62.6
- wavelength_um: 0.845
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing apparatus and electronic device". It has 7 elements with spherical surfaces only. The
focal length is 2.03 mm at f/2.8, with a half field of 62.6 degrees.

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
| 1 | 12.718 | 0.8 | 1.718 / 54.5 | element 1 |
| 2 | 2.052 | 1.8 | air |  |
| 3 | 3.709 | 1.46 | 1.657 / 32.3 | element 2 |
| 4 | 2.172 | 0.28 | air |  |
| 5 | 8.726 | 1.07 | 1.821 / 23.8 | element 3 |
| 6 | infinity | 0.02 | air |  |
| 7 | infinity | 0.02 | air | stop |
| 8 | infinity | 3 | 1.79 / 46.5 | element 4 |
| 9 | -3.341 | 0.82 | air |  |
| 10 | 5.458 | 2.3 | 1.668 / 55.2 | element 5 |
| 11 | -3.561 | 0.01 | 1.503 / 38.8 | element 6 |
| 12 | -3.558 | 0.6 | 1.821 / 23.8 | element 7 |
| 13 | -22.327 | 0.8 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.688 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.81 | mm | 0.102 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.63 | mm | 0.085 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.59 | mm | 0.0287 | printed | TABLE-US-00004 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
