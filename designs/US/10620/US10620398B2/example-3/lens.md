# Telephoto lens, 18 elements, 122.19 mm, f/2.88

- lens: US10620398B2/example-3
- source: US10620398B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 122.19
- f_number: 2.88
- half_field_deg: 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 18 elements with spherical
surfaces only. The focal length is 122.19 mm at f/2.88, with a half field of 6.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 315.10115 | 3.57 | 1.6398 / 34.47 | element 1 |
| 2 | -269.45621 | 0.5 | air |  |
| 3 | 245.50553 | 3.239 | 1.603 / 65.44 | element 2 |
| 4 | -71798.38632 | 0.277 | air |  |
| 5 | 80.33138 | 3.953 | 1.43875 / 94.66 | element 3 |
| 6 | 378.85126 | 0.136 | air |  |
| 7 | 103.57496 | 4.191 | 1.762 / 40.1 | element 4 |
| 8 | -318.22221 | 1.4 | 2.001 / 29.13 | element 5 |
| 9 | 209.0925 | 4.607 | air |  |
| 10 | -387.29643 | 1.315 | 1.48749 / 70.24 | element 6 |
| 11 | 47.51785 | 32.238 | air |  |
| 12 | infinity | 31.338 | air | stop |
| 13 | 41.12143 | 4.044 | 1.43875 / 94.66 | element 7 |
| 14 | -182.22016 | 0.1 | air |  |
| 15 | 52.0866 | 1.01 | 1.7495 / 35.33 | element 8 |
| 16 | 20.25909 | 5.014 | 1.59522 / 67.73 | element 9 |
| 17 | 207.52431 | 2.497 | air |  |
| 18 | 480.50586 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 29.80267 | 2.447 | air |  |
| 20 | 41.22579 | 3.401 | 1.6968 / 55.53 | element 11 |
| 21 | -196.40356 | 3 | air |  |
| 22 | 253.47108 | 0.96 | 1.755 / 52.32 | element 12 |
| 23 | 17.54862 | 2.8 | 2.001 / 29.13 | element 13 |
| 24 | 25.95615 | 3.2 | air |  |
| 25 | -85 | 1.5 | 1.62041 / 60.29 | element 14 |
| 26 | 165 | 4.654 | air |  |
| 27 | -59.14254 | 0.928 | 1.59522 / 67.73 | element 15 |
| 28 | 63.75044 | 4.5 | 2.00069 / 25.46 | element 16 |
| 29 | -62.32024 | 3.404 | air |  |
| 30 | 39.71653 | 6.5 | 1.6968 / 55.53 | element 17 |
| 31 | -59.22904 | 4 | air |  |
| 32 | -52.74432 | 1.25 | 2.001 / 29.13 | element 18 |
| 33 | 399 | 28.403 | air |  |
| 34 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 122.19 | mm | 0.489 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
