# Telephoto lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-5
- source: US6421189B1
- example: Embodiment 5, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field
of 10.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.769 | 8.442 | 1.618 / 63.4 | element 1 |
| 2 | -2741.576 | 0.2 | air |  |
| 3 | 45.591 | 8.765 | 1.618 / 63.4 | element 2 |
| 4 | 154.715 | 1.058 | air |  |
| 5 | 385.375 | 8 | 1.6398 / 34.5 | element 3 |
| 6 | 32.234 | 9.976 | air |  |
| 7 | infinity | 1.8 | air | stop in the patent, stop |
| 8 | 289.341 | 5 | 1.80518 / 25.4 | 7 in the patent, element 4 |
| 9 | -153.729 | 2 | 1.79952 / 42.2 | 8 in the patent, element 5 |
| 10 | 80.924 | 44.955 | air | 9 in the patent |
| 11 | 115.594 | 4.2 | 1.48749 / 70.2 | 10 in the patent, element 6 |
| 12 | -344.851 | 94.260963 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 94.26 | mm | 0.377 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 1 is printed as 67.769 and taken as 65.769. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length and the
  sharpest picture.
