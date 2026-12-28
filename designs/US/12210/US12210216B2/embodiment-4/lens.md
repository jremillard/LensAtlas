# Wide-angle lens, 7 elements, 2.425 mm, f/1.64

- lens: US12210216B2/embodiment-4
- source: US12210216B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.425
- f_number: 1.64
- half_field_deg: 76.54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements with spherical surfaces only. The focal length is 2.425 mm at
f/1.64, with a half field of 76.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 5000 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.5404 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.981269982 | 1.474 | 1.834 / 37.21 | element 1 |
| 2 | 3.432697884 | 2.803 | air |  |
| 3 | 9.23621204 | 0.7 | 1.589 / 61.25 | element 2 |
| 4 | 3.161130064 | 1.551 | air |  |
| 5 | 8.169233822 | 2.553 | 1.946 / 17.94 | element 3 |
| 6 | 6.28547869 | 0.268 | air |  |
| 7 | infinity | 0.359 | air | stop |
| 8 | 21.89798428 | 3.69 | 1.835 / 42.73 | element 4 |
| 9 | -6.402630433 | 0.848 | air |  |
| 10 | 12.44445741 | 2.981 | 1.593 / 68.34 | element 5 |
| 11 | -8.77426293 | 0.082 | air |  |
| 12 | 10.39872536 | 2.196 | 1.593 / 68.34 | element 6 |
| 13 | -5.521500934 | 0.001 | air |  |
| 14 | -5.521500934 | 0.7 | 1.946 / 17.94 | element 7 |
| 15 | -33.87179944 | 0.442 | air |  |
| 16 | infinity | 0.55 | 1.516 / 64.16 |  |
| 17 | infinity | 2.803 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.425 | mm | 0.0097 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.543 | mm | 0.0603 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.497 | mm | 0.068 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -84.446 | mm | 0.676 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.283 | mm | 0.0503 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.136 | mm | 0.0731 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.397 | mm | 0.0512 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -6.989 | mm | 0.0559 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.5404 deg | 3.91 | mm | 0.0782 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful value** `f_element7` (calculated -7.05815): element focal lengths are computed at the
  555 nm reference wavelength, not with the listed d-line index 1.946/17.94.
- **Doubtful value** `ih` (calculated 3.27769): the printed height may be that of the image sensor,
  or a rounded field angle.
