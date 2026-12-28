# Wide-angle lens, 7 elements, 2.16 mm, f/2.3

- lens: US10241301B2/embodiment-6
- source: US10241301B2
- example: Embodiment 6, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.16
- f_number: 2.3
- half_field_deg: 67.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing apparatus and electronic device". It has 7 elements with spherical surfaces only.
The focal length is 2.16 mm at f/2.3, with a half field of 67.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 67.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.844 | 1.044 | 1.697 / 55.5 | element 1 |
| 2 | 3.963 | 5.711 | air |  |
| 3 | 8.649 | 2.2 | 1.517 / 64.2 | element 2 |
| 4 | 3.188 | 0.614 | air |  |
| 5 | 3.568 | 1.665 | 1.847 / 23.8 | element 3 |
| 6 | 3.011 | 0.606 | air |  |
| 7 | infinity | 0.027 | air | stop |
| 8 | 4.35 | 1.818 | 1.804 / 46.5 | element 4 |
| 9 | -7.343 | 0.612 | air |  |
| 10 | 16.294 | 2.497 | 1.678 / 55.2 | element 5 |
| 11 | -1.971 | 0.013 | 1.514 / 38.8 | element 6 |
| 12 | -1.971 | 2.248 | 1.847 / 23.8 | element 7 |
| 13 | -5.947 | 1.044 | air |  |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 2.257 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.16 | mm | 0.00864 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.03 | mm | 0.0402 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.33 | mm | 0.0906 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 61.6 | mm | 0.493 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
