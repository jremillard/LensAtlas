# Zoom lens, 14 elements, 0.27 to 2.78 mm, f/1.8 to 2

- lens: US4087160A/table-b
- source: US4087160A
- example: Table B in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 0.27 to 2.78
- f_number: 1.8 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Camera objective of variable
focal length". It has 14 elements with spherical surfaces only. The focal length is 0.27 to 2.78 mm
at f/1.8 to 2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.085 behind surface 18, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.155.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d7 | d12 | d14 | d26 |
|---|---|---|---|---|---|---|
| 1 | 0.27 | 1.8 | 0.031 | 1.402 | 0.122 | 0.5728116 |
| 2 | 1 | not given | 0.994 | 0.258 | 0.303 | 0.5733466 |
| 3 | 2.78 | 2 | 1.373 | 0.155 | 0.028 | 0.5741964 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.127 | 0.11 | 1.805 / 25.4 | element 1 |
| 2 | 2.801 | 0.43 | 1.62 / 60.3 | element 2 |
| 3 | -5.218 | 0 | air |  |
| 4 | 2.308 | 0.17 | 1.622 / 53.2 | element 3 |
| 5 | 4.175 | 0 | air |  |
| 6 | 1.643 | 0.24 | 1.643 / 48 | element 4 |
| 7 | 3.972 | d7 | air |  |
| 8 | 4.332 | 0.04 | 1.691 / 54.7 | element 5 |
| 9 | 0.473 | 0.23 | air |  |
| 10 | -1.128 | 0.04 | 1.62 / 60.3 | element 6 |
| 11 | 0.626 | 0.15 | 1.805 / 25.4 | element 7 |
| 12 | 3.189 | d12 | air |  |
| 13 | -0.99 | 0.04 | 1.788 / 47.4 | element 8 |
| 14 | -3.946 | d14 | air |  |
| 15 | 0.982 | 0.1 | 1.682 / 48.2 | element 9 |
| 16 | -3.593 | 0.04 | air |  |
| 17 | infinity | 0.22 | 1.517 / 64.2 | element 10 |
| 18 | infinity | 0.17 | air |  |
| 19 | 1.885 | 0.09 | 1.744 / 44.8 | element 11 |
| 20 | -2.897 | 0.02 | air |  |
| 21 | 0.653 | 0.11 | 1.744 / 44.8 | element 12 |
| 22 | infinity | 0.03 | air |  |
| 23 | -0.869 | 0.31 | 1.847 / 23.8 | element 13 |
| 24 | 0.506 | 0.05 | air |  |
| 25 | 1.404 | 0.21 | 1.735 / 41.6 | element 14 |
| 26 | -0.533 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.27 | mm | 0.006 | printed | Table B in text.md |
| f_2 | focal length | position 2 | 1 | mm | 0.006 | printed | Table B in text.md |
| f_3 | focal length | position 3 | 2.78 | mm | 0.006 | printed | Table B in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the image diagonal 0.31.
- Lengths are for a middle focal length of 1 and have two or three decimals. The short focal length
  is printed with two digits (0.27); calculated: 0.274.
- The plate between the last fixed front lens and the diaphragm is a prism for the finder, given as
  a glass block.
- The thickness d'8 of the third lens group is printed as 0.01, in the claims too. Such a lens would
  be 47 times wider than thick. Used: 0.04, like its neighbors L'5 and L'6. With it the middle and
  long focal lengths are 1.002 and 2.784 (printed 1 and 2.78); with 0.01 they are 1.021 and 2.843.
- Stop: the patent calls the space behind the prism the diaphragm space.
- The table was read by an AI from the text of the patent and traced before it was taken.
