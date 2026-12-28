# Telephoto lens, 9 elements, 124.905 mm, f/2.88

- lens: US11307391B2/embodiment-2
- source: US11307391B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 124.905
- f_number: 2.88
- half_field_deg: 9.77
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by TAMRON CO., LTD. from the patent "Imaging lens and imaging device". It has 9
elements with spherical surfaces only. The focal length is 124.905 mm at f/2.88, with a half field
of 9.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.935 | 6.296 | 1.84666 / 23.78 | element 1 |
| 2 | -925.86 | 0.3 | air |  |
| 3 | 31.98 | 9.463 | 1.497 / 81.61 | element 2 |
| 4 | -126.259 | 1 | 1.85478 / 24.8 | element 3 |
| 5 | 26.208 | 8.484 | air |  |
| 6 | 29.318 | 6.757 | 1.72916 / 54.67 | element 4 |
| 7 | -266.015 | 1.891 | air |  |
| 8 | -312.891 | 1 | 1.834 / 37.35 | element 5 |
| 9 | 27.536 | 14.255 | air |  |
| 10 | infinity | 1.424 | air | stop |
| 11 | 115.105 | 4.373 | 1.84666 / 23.78 | element 6 |
| 12 | -42.874 | 0.3 | air |  |
| 13 | 210.096 | 1 | 1.83481 / 42.72 | element 7 |
| 14 | 49.131 | 16.293 | air |  |
| 15 | -24.308 | 1.934 | 1.84666 / 23.78 | element 8 |
| 16 | -55.603 | 5.591 | air |  |
| 17 | 74.835 | 3.505 | 1.64769 / 33.84 | element 9 |
| 18 | -396.523 | 32.434 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 124.905 | mm | 0.5 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.765 deg | 21.633 | mm | 0.433 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
