# Wide-angle lens, 7 elements, 1.68 mm, f/1.7

- lens: US10241301B2/embodiment-8
- source: US10241301B2
- example: Embodiment 8, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.68
- f_number: 1.7
- half_field_deg: 61.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing apparatus and electronic device". It has 7 elements with spherical surfaces only.
The focal length is 1.68 mm at f/1.7, with a half field of 61.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 61.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 118.493 | 0.8 | 1.733 / 54 | element 1 |
| 2 | 3.447 | 5.5 | air |  |
| 3 | 27.211 | 4 | 1.779 / 40.6 | element 2 |
| 4 | 3.531 | 0.177 | air |  |
| 5 | 4.33 | 2.7 | 1.847 / 23.8 | element 3 |
| 6 | 5.212 | 0.363 | air |  |
| 7 | infinity | 0.02 | air | stop |
| 8 | 5.483 | 3 | 1.804 / 46.5 | element 4 |
| 9 | -6.792 | 0.06 | air |  |
| 10 | 5.863 | 3 | 1.678 / 55.2 | element 5 |
| 11 | -2.698 | 0.01 | 1.514 / 38.8 | element 6 |
| 12 | -2.698 | 1.427 | 1.847 / 23.8 | element 7 |
| 13 | -12.233 | 0.799 | air |  |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 2.263 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.68 | mm | 0.00672 | printed | TABLE-US-00017 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00017 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.63 | mm | 0.045 | printed | TABLE-US-00017 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.58 | mm | 0.101 | printed | TABLE-US-00017 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00017 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00017 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.39 | mm | 0.0351 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
