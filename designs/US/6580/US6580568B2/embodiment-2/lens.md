# Telephoto lens, 7 elements, 292.49 mm, f/5.7

- lens: US6580568B2/embodiment-2
- source: US6580568B2
- example: Embodiment 2, in text.md
- type: telephoto lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 292.49
- f_number: 5.7
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Pentax Corporation from the patent "Telephoto lens system". It has 7 elements
with spherical surfaces only. The focal length is 292.49 mm at f/5.7, with a half field of 6.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.239 | 7.848 | 1.48749 / 70.2 | element 1 |
| 2 | -261.923 | 0.5 | air |  |
| 3 | 70.888 | 8.019 | 1.497 / 81.6 | element 2 |
| 4 | -2988.251 | 1.422 | air |  |
| 5 | -337.621 | 3.2 | 1.66998 / 39.3 | element 3 |
| 6 | 92.178 | 26.855 | air |  |
| 7 | 3217.733 | 2.8 | 1.65412 / 39.7 | element 4 |
| 8 | 58.862 | 8.611 | air |  |
| 9 | 70.27 | 4.039 | 1.80518 / 25.4 | element 5 |
| 10 | 131.369 | 28.265 | air |  |
| 11 | 5471.285 | 4.463 | 1.61772 / 49.8 | element 6 |
| 12 | -83.875 | 13.466 | air |  |
| 13 | infinity | 24.419 | air | stop in the patent, stop |
| 14 | -60.849 | 2.5 | 1.79952 / 42.2 | 13 in the patent, element 7 |
| 15 | -152.822 | 117.593718 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 292.49 | mm | 1.17 | printed | lens table of Embodiment 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 117.59 | mm | 0.47 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
