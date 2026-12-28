# Telephoto lens, 15 elements, 146.214 mm, f/2.91

- lens: US8976458B2/embodiment-4
- source: US8976458B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 146.214
- f_number: 2.91
- half_field_deg: 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Inner
focus lens system, interchangeable lens apparatus and camera system". It has 15 elements with
spherical surfaces only. The focal length is 146.214 mm at f/2.91, with a half field of 4.22
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4.2187 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.9771 | 6.2941 | 1.84666 / 23.8 | element 1 |
| 2 | 141.5596 | 12.794 | air |  |
| 3 | 51.5399 | 4.2699 | 1.497 / 81.6 | element 2 |
| 4 | 131.3754 | 0.2 | air |  |
| 5 | 33.0663 | 7.086 | 1.497 / 81.6 | element 3 |
| 6 | 14424.7905 | 1.6 | 2.00069 / 25.5 | element 4 |
| 7 | 27.845 | 5.8271 | air |  |
| 8 | 41.8865 | 3.2865 | 1.59349 / 67 | element 5 |
| 9 | 212.4186 | 2 | air |  |
| 10 | 120.5972 | 1.05 | 1.7725 / 49.6 | element 6 |
| 11 | 43.1649 | 14.1607 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 40.6911 | 4.4295 | 1.8042 / 46.5 | element 7 |
| 14 | -26.1972 | 1 | 1.78472 / 25.7 | element 8 |
| 15 | 20.1466 | 2.8135 | air |  |
| 16 | 35.0753 | 2.7552 | 1.883 / 40.8 | element 9 |
| 17 | -159.3937 | 2.2604 | air |  |
| 18 | -64.8432 | 1.2 | 1.92286 / 20.9 | element 10 |
| 19 | 15.9692 | 10.0245 | 1.84666 / 23.8 | element 11 |
| 20 | -16.174 | 0.8 | 1.8042 / 46.5 | element 12 |
| 21 | 34.3622 | 5.2604 | air |  |
| 22 | 2369.5961 | 2.8468 | 1.84666 / 23.8 | element 13 |
| 23 | -23.3797 | 1 | 1.48749 / 70.4 | element 14 |
| 24 | -104.0268 | 11.9632 | air |  |
| 25 | -24.7194 | 1.8369 | 1.48749 / 70.4 | element 15 |
| 26 | -18.4664 | 29.7992 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 146.2137 | mm | 0.585 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 4.2187 deg | 10.815 | mm | 0.216 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
