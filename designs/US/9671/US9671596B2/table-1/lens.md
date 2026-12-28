# Telephoto lens, 10 elements, 195.998 mm, f/3.18

- lens: US9671596B2/table-1
- source: US9671596B2
- example: Table 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195.998
- f_number: 3.18
- half_field_deg: 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Plurality of imaging optical systems and
image pickup apparatus using the same". It has 10 elements with spherical surfaces only. The focal
length is 195.998 mm at f/3.18, with a half field of 3.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.986 | 6.449 | 1.48749 / 70.23 | element 1 |
| 2 | 679.711 | 2 | air |  |
| 3 | 52.008 | 10.412 | 1.497 / 81.54 | element 2 |
| 4 | 133.435 | 18.71 | air |  |
| 5 | 72.403 | 2 | 1.7725 / 49.6 | element 3 |
| 6 | 30.114 | 11.959 | 1.497 / 81.61 | element 4 |
| 7 | 1931.805 | 1.1 | air |  |
| 8 | 46.268 | 8.5 | 1.497 / 81.61 | element 5 |
| 9 | -90.298 | 2 | 1.6968 / 55.53 | element 6 |
| 10 | 50.008 | 10.555 | air |  |
| 11 | infinity | 11 | air | stop |
| 12 | -272.027 | 2.1 | 1.84666 / 23.78 | element 7 |
| 13 | -58.125 | 1 | 1.65412 / 39.68 | element 8 |
| 14 | 33.116 | 23.68 | air |  |
| 15 | 156.817 | 1 | 1.7847 / 26.29 | element 9 |
| 16 | 59.134 | 15.5 | air |  |
| 17 | 67.376 | 4.264 | 1.834 / 37.16 | element 10 |
| 18 | -111.407 | 35.658379 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195.998 | mm | 0.784 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 35.658 | mm | 0.143 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
