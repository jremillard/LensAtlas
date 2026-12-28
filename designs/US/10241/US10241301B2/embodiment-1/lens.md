# Infrared lens, 7 elements, 2.1 mm, f/2.8

- lens: US10241301B2/embodiment-1
- source: US10241301B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 2.8
- half_field_deg: 62.7
- wavelength_um: 0.845
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing apparatus and electronic device". It has 7 elements with spherical surfaces only. The
focal length is 2.1 mm at f/2.8, with a half field of 62.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.845 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 62.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.806 | 0.8 | 1.718 / 54.5 | element 1 |
| 2 | 2.158 | 1.85 | air |  |
| 3 | 3.752 | 1.46 | 1.657 / 32.3 | element 2 |
| 4 | 2.561 | 0.27 | air |  |
| 5 | 7.617 | 1.13 | 1.821 / 23.8 | element 3 |
| 6 | infinity | 0.15 | air |  |
| 7 | infinity | 0.57 | air | stop |
| 8 | -33.649 | 2.49 | 1.79 / 46.5 | element 4 |
| 9 | -3.867 | 0.1 | air |  |
| 10 | 5.235 | 2.33 | 1.668 / 55.2 | element 5 |
| 11 | -3.59 | 0.01 | 1.503 / 38.8 | element 6 |
| 12 | -3.585 | 0.6 | 1.821 / 23.8 | element 7 |
| 13 | -24.476 | 0.8 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 2.139 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.89 | mm | 0.191 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.28 | mm | 0.0742 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.33 | mm | 0.0426 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.19 | mm | 0.0415 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
