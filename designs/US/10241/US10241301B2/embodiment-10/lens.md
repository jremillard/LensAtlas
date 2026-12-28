# Infrared lens, 6 elements, 1.62 mm, f/2.85

- lens: US10241301B2/embodiment-10
- source: US10241301B2
- example: Embodiment 10, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 2.85
- half_field_deg: 83.1
- wavelength_um: 0.845
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing apparatus and electronic device". It has 6 elements with spherical surfaces only. The
focal length is 1.62 mm at f/2.85, with a half field of 83.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.845 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 83.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.783 | 2.261 | 1.718 / 54.5 | element 1 |
| 2 | 1.926 | 1.324 | air |  |
| 3 | 22.816 | 1.677 | 1.657 / 32.3 | element 2 |
| 4 | 10.688 | 0.172 | air |  |
| 5 | -52.228 | 1.364 | 1.821 / 23.8 | element 3 |
| 6 | -5.403 | 0.129 | air |  |
| 7 | infinity | 0.57 | air | stop |
| 8 | -8.338 | 2.425 | 1.79 / 46.5 | element 4 |
| 9 | -3.979 | 0.177 | air |  |
| 10 | 9.757 | 2.597 | 1.727 / 53.3 | element 5 |
| 11 | -18.223 | 0.311 | air |  |
| 12 | 4.186 | 1.995 | 1.695 / 20 | element 6 |
| 13 | 4.631 | 0.825 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.14 | mm | 0.0251 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -32.38 | mm | 0.259 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.73 | mm | 0.0618 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.1 | mm | 0.0728 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 22.06 | mm | 0.176 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
