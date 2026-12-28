# Zoom lens, 17 elements, 71.75 to 292.5 mm, f/4.1 to 5.75

- lens: US8228605B2/embodiment-1
- source: US8228605B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 71.75 to 292.5
- f_number: 4.1 to 5.75
- half_field_deg: 16.84 to 4.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Tamron Co., Ltd. from the patent "Anti-vibration zoom lens optics". It has 17
elements with spherical surfaces only. The focal length is 71.75 to 292.5 mm at f/4.1 to 5.75, with
a half field of 16.84 to 4.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d16 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 71.75 | 4.1 | 16.835 | 3.3174 | 42.3914 | 3 | 39.519143 |
| 2 | 150 | 4.95 | 8.205 | 30.2493 | 22.9397 | 4.6539 | 57.319971 |
| 3 | 292.5 | 5.75 | 4.23 | 48.9533 | 2 | 10.9622 | 71.958287 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2896.6252 | 3.1 | 1.48749 / 70.2 | element 1 |
| 2 | -274.9662 | 17.2354 | air |  |
| 3 | 71.4852 | 1.5 | 1.79414 / 31.6 | element 2 |
| 4 | 50.1146 | 8.5 | 1.497 / 81.5 | element 3 |
| 5 | -698.1774 | d5 | air |  |
| 6 | -164.7631 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 55.0908 | 4.005 | air |  |
| 8 | -46.0129 | 1.2 | 1.63065 / 61.7 | element 5 |
| 9 | 61.9044 | 3.7852 | 1.84666 / 23.8 | element 6 |
| 10 | -352.9523 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 132.7141 | 4.0012 | 1.618 / 63.4 | element 7 |
| 13 | -108.062 | 0.2 | air |  |
| 14 | 52.7333 | 6.5539 | 1.497 / 81.5 | element 8 |
| 15 | -52.3709 | 1 | 1.87165 / 33.5 | element 9 |
| 16 | 4415.1572 | d16 | air |  |
| 17 | 36.8584 | 5.4137 | 1.48749 / 70.2 | element 10 |
| 18 | -236.4356 | 1 | 1.87254 / 38.4 | element 11 |
| 19 | 192.3125 | 4.4462 | air |  |
| 20 | 74.3067 | 3.7217 | 1.497 / 81.6 | element 12 |
| 21 | -136.7264 | 10.6574 | air |  |
| 22 | 143.809 | 2.8015 | 1.84344 / 23.9 | element 13 |
| 23 | -52.1633 | 1 | 1.85509 / 42.5 | element 14 |
| 24 | 33.8334 | 8.993 | air |  |
| 25 | 62.0252 | 2.9514 | 1.66352 / 32.9 | element 15 |
| 26 | 6375.8434 | 8.0674 | air |  |
| 27 | -20.1243 | 1.5 | 1.883 / 40.8 | element 16 |
| 28 | -48.6288 | 0.2192 | air |  |
| 29 | 112.3323 | 3.8777 | 1.52933 / 60 | element 17 |
| 30 | -87.1212 | d30 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 71.75 | mm | 0.287 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.5207 | mm | 0.158 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 150 | mm | 0.6 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.3227 | mm | 0.229 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 292.5 | mm | 1.17 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.9618 | mm | 0.288 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
