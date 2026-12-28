# Telephoto lens, 11 elements, 50.19 mm, f/1.86

- lens: US10754169B2/embodiment-9
- source: US10754169B2
- example: Embodiment 9, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50.19
- f_number: 1.86
- half_field_deg: 10.83
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus including the same". It has 11 elements with spherical surfaces only. The focal length is
50.19 mm at f/1.86, with a half field of 10.83 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.273 | 6.04 | 1.6968 / 55.5 | element 1 |
| 2 | 1826.364 | 0.15 | air |  |
| 3 | 30.464 | 3.08 | 1.7725 / 49.6 | element 2 |
| 4 | 49.464 | 2.74 | air |  |
| 5 | 657.299 | 1.2 | 1.72151 / 29.2 | element 3 |
| 6 | 19.848 | 9.72 | air |  |
| 7 | 26.307 | 3.42 | 1.6968 / 55.5 | element 4 |
| 8 | -1022.91 | 1.85 | air |  |
| 9 | infinity | 2.15 | air | stop |
| 10 | 2435.118 | 0.8 | 1.48749 / 70.2 | element 5 |
| 11 | 27.805 | 3.89 | air |  |
| 12 | -35.291 | 2.11 | 1.92286 / 20.9 | element 6 |
| 13 | -18.463 | 0.8 | 1.56732 / 42.8 | element 7 |
| 14 | 30.158 | 2.88 | air |  |
| 15 | 23.307 | 9.52 | 1.497 / 81.5 | element 8 |
| 16 | -14.956 | 1 | 1.85478 / 24.8 | element 9 |
| 17 | -42.64 | 0.15 | air |  |
| 18 | 46.598 | 6.33 | 1.90366 / 31.3 | element 10 |
| 19 | -37.059 | 5.81 | air |  |
| 20 | -20.51 | 1 | 1.72825 / 28.5 | element 11 |
| 21 | -196.162 | 9.99 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50.19 | mm | 0.201 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 9.99 | mm | 0.04 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 10.83 deg | 9.6 | mm | 0.192 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
