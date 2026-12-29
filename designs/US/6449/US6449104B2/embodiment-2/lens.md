# Telephoto lens, 6 elements, 26.9 mm, f/1.44

- lens: US6449104B2/embodiment-2
- source: US6449104B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 26.9
- f_number: 1.44
- half_field_deg: 1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Fuji Photo Optical Co., LTD from the patent "Gaussian lens". It has 6 elements
with spherical surfaces only. The focal length is 26.9 mm at f/1.44, with a half field of 1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.7 | 4.17 | 1.7725 / 49.6 | element 1 |
| 2 | -889.46 | 0.08 | air |  |
| 3 | 15.7 | 2.96 | 1.7725 / 49.6 | element 2 |
| 4 | 21.86 | 1.49 | air |  |
| 5 | -3928.11 | 0.98 | 1.6668 / 33 | element 3 |
| 6 | 10.4 | 4.79 | air |  |
| 7 | infinity | 4.91 | air | stop |
| 8 | -13.54 | 0.98 | 1.74076 / 27.8 | element 4 |
| 9 | 12.33 | 5.56 | 1.70153 / 41.2 | element 5 |
| 10 | -13.98 | 0.06 | air |  |
| 11 | 20.1 | 2.92 | 1.8348 / 42.7 | element 6 |
| 12 | -3108.03 | 0 | air |  |
| 13 | infinity | 5 | 1.5168 / 64.2 |  |
| 14 | infinity | 10.935753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 26.9 | mm | 0.108 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 10.97 | mm | 0.0439 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
