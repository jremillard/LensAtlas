# Telephoto lens, 6 elements, 196 mm, f/4.1

- lens: US6421189B1/embodiment-1
- source: US6421189B1
- example: Embodiment 1, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 196
- f_number: 4.1
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 6 elements with spherical surfaces only. The focal length is 196 mm at f/4.1, with a half field
of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.228 | 8.834 | 1.618 / 63.4 | element 1 |
| 2 | -1674.369 | 0.2 | air |  |
| 3 | 45.693 | 6.629 | 1.618 / 63.4 | element 2 |
| 4 | 114.813 | 2.169 | air |  |
| 5 | 754.108 | 5.491 | 1.62004 / 36.3 | element 3 |
| 6 | 31.055 | 6.459 | air |  |
| 7 | 318.607 | 4.844 | 1.72 / 43.7 | element 4 |
| 8 | -46.723 | 2 | 1.72 / 50.2 | element 5 |
| 9 | 95.737 | 30 | air |  |
| 10 | infinity | 18.981 | air | stop in the patent, stop |
| 11 | 177.96 | 5 | 1.57099 / 50.8 | 10 in the patent, element 6 |
| 12 | -419.264 | 98.719164 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 196 | mm | 0.784 | printed | lens table of Embodiment 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 98.71 | mm | 0.395 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
