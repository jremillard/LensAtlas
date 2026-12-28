# Infrared lens, 10 elements, 3.67 mm, f/1.5

- lens: US10007086B2/embodiment-7
- source: US10007086B2
- example: Embodiment 7, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 10
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.67
- f_number: 1.5
- half_field_deg: 42.4
- wavelength_um: 0.9
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 10 elements with spherical surfaces
only. The focal length is 3.67 mm at f/1.5, with a half field of 42.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.9 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.558 | 0.8 | 1.77 / 44.1 | element 1 |
| 2 | 2.598 | 1.863 | air |  |
| 3 | -15.029 | 0.619 | 1.697 / 29.5 | element 2 |
| 4 | 7.467 | 0.01 | 1.502 / 38.8 | element 3 |
| 5 | 7.467 | 1.789 | 1.993 / 29.1 | element 4 |
| 6 | -13.068 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 9.13 | 1.814 | 1.789 / 40.6 | element 5 |
| 9 | -7.088 | 0.01 | 1.502 / 38.8 | element 6 |
| 10 | -7.088 | 0.6 | 1.993 / 29.1 | element 7 |
| 11 | 10.084 | 0.476 | air |  |
| 12 | -16.775 | 2.198 | 1.789 / 40.6 | element 8 |
| 13 | -5.482 | 0.1 | air |  |
| 14 | 32.709 | 1.634 | 1.789 / 40.6 | element 9 |
| 15 | -14.789 | 0.1 | air |  |
| 16 | 8.596 | 2.787 | 1.789 / 40.6 | element 10 |
| 17 | 13.556 | 1.5 | air |  |
| 18 | infinity | 0.4 | 1.509 / 64.2 |  |
| 19 | infinity | 1.999 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.67 | mm | 0.0147 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.13 | mm | 0.049 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.08 | mm | 0.0566 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.32 | mm | 0.0426 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00015 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 9.51 | mm | 0.0761 | printed | TABLE-US-00015 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 13.11 | mm | 0.105 | printed | TABLE-US-00015 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 23.88 | mm | 0.191 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
