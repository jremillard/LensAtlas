# Zoom lens, 7 elements, 5.9 to 11.8 mm

- lens: US6985304B2/embodiment-3
- source: US6985304B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.9 to 11.8
- f_number: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nittoh Kogaku K.K. from the patent "Lens system and camera". It has 7 elements with
spherical surfaces only. The focal length is 5.9 to 11.8 mm. The table gives 3 positions.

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
| 1 | 5.9 | 2.84 | not given | 20.81 | 2.18 | 5.025321 |
| 2 | 8.34 | 2.84 | not given | 9.5 | 4.4 | 5.020238 |
| 3 | 11.8 | 2.83 | not given | 1.5 | 7.57 | 4.997989 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.221 | 1.1 | 1.834 / 37.34 | element 1 |
| 2 | 9.438 | 2.8 | air |  |
| 3 | -35.638 | 1 | 1.63854 / 55.45 | element 2 |
| 4 | 9.548 | 3.8 | 1.834 / 37.34 | element 3 |
| 5 | -100.053 | d5 | air |  |
| 6 | infinity | 0.5 | air | stop |
| 7 | 5.156 | 2.4 | 1.7433 / 49.22 | element 4 |
| 8 | -127.076 | 1.8 | air |  |
| 9 | -5.504 | 1 | 1.78472 / 25.72 | element 5 |
| 10 | 5.05 | 0.8 | air |  |
| 11 | 10.318 | 1.8 | 1.7433 / 49.22 | element 6 |
| 12 | -9.167 | d12 | air |  |
| 13 | 14.199 | 2 | 1.7433 / 49.22 | element 7 |
| 14 | -62.25 | d14 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.9 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.34 | mm | 0.0334 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 11.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 5 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this height.
