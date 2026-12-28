# Telephoto lens, 9 elements, 143.416 mm, f/2.88

- lens: US11307391B2/embodiment-5
- source: US11307391B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 143.416
- f_number: 2.88
- half_field_deg: 8.48
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 9
elements with spherical surfaces only. The focal length is 143.416 mm at f/2.88, with a half field
of 8.48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.481 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.771 | 6.069 | 1.84666 / 23.78 | element 1 |
| 2 | 492.498 | 20.673 | air |  |
| 3 | 35.025 | 7.641 | 1.497 / 81.61 | element 2 |
| 4 | -267.483 | 1.745 | 1.85478 / 24.8 | element 3 |
| 5 | 32.196 | 5.806 | air |  |
| 6 | 37.341 | 5.426 | 1.72916 / 54.67 | element 4 |
| 7 | -1774.625 | 1.988 | air |  |
| 8 | -1990.341 | 1 | 1.84666 / 23.78 | element 5 |
| 9 | 43.578 | 10.096 | air |  |
| 10 | infinity | 17.719 | air | stop |
| 11 | 235.202 | 3.418 | 1.84666 / 23.78 | element 6 |
| 12 | -55.114 | 9.714 | air |  |
| 13 | -88.925 | 1 | 1.72916 / 54.67 | element 7 |
| 14 | 155.484 | 8.186 | air |  |
| 15 | -27.002 | 1 | 1.72916 / 54.67 | element 8 |
| 16 | -89.394 | 0.3 | air |  |
| 17 | 225.59 | 3.864 | 1.72825 / 28.32 | element 9 |
| 18 | -67.719 | 31.201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 143.416 | mm | 0.574 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 8.481 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
