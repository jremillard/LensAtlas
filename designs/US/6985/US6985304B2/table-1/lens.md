# Zoom lens, 7 elements, 4.98 to 9.96 mm

- lens: US6985304B2/table-1
- source: US6985304B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.98 to 9.96
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nittoh Kogaku K.K. from the patent "Lens system and camera". It has 7 elements with
spherical surfaces only. The focal length is 4.98 to 9.96 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 2.84.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | image height | F-number | d5 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 4.98 | 2.84 | not given | 18.4 | 1.5 | 5.022032 |
| 2 | 7.04 | 2.83 | not given | 8.48 | 3.81 | 5.016028 |
| 3 | 9.96 | 2.83 | not given | 1.5 | 7.12 | 4.981312 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 22.753 | 1.2 | 1.834 / 37.34 | element 1 |
| 2 | 8.014 | 3.1 | air |  |
| 3 | -30.623 | 1 | 1.63854 / 55.45 | element 2 |
| 4 | 8.321 | 4.2 | 1.834 / 37.34 | element 3 |
| 5 | -87.838 | d5 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 5.355 | 2.6 | 1.7433 / 49.22 | element 4 |
| 8 | -26.306 | 1.8 | air |  |
| 9 | -4.124 | 1 | 1.84666 / 23.78 | element 5 |
| 10 | 8.249 | 0.6 | air |  |
| 11 | -165.952 | 1.8 | 1.7433 / 49.22 | element 6 |
| 12 | -5.217 | d12 | air |  |
| 13 | 21.791 | 2.3 | 1.7859 / 43.93 | element 7 |
| 14 | -20.078 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.98 | mm | 0.0199 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 7.04 | mm | 0.0282 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 9.96 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
