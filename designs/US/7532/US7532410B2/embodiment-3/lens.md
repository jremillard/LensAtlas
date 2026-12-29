# Zoom lens, 11 elements, 14.7 to 17.64 mm, f/1.6 to 1.8

- lens: US7532410B2/embodiment-3
- source: US7532410B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 14.7 to 17.64
- f_number: 1.6 to 1.8
- half_field_deg: 28.6 to 24.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Projecting zoom lens and projection type display
device". It has 11 elements with spherical surfaces only. The focal length is 14.7 to 17.64 mm at
f/1.6 to 1.8, with a half field of 28.6 to 24.4 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d10 | d12 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 14.7 | 1.6 | 28.6 | 8.32 | 23.62 | 1 | 0.94 | -0.111682 |
| 2 | 17.64 | 1.8 | 24.4 | 0.99 | 24.07 | 4.63 | 4.18 | -0.154811 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.427 | 4.09 | 1.83114 / 44.9 | element 1 |
| 2 | 495.016 | 1 | air |  |
| 3 | 39.306 | 1.5 | 1.72502 / 55.2 | element 2 |
| 4 | 15.36 | 6.43 | air |  |
| 5 | -45.783 | 1.5 | 1.8451 / 37.2 | element 3 |
| 6 | 32.803 | 9.65 | air |  |
| 7 | -71.472 | 2.9 | 1.69367 / 30.5 | element 4 |
| 8 | -29.917 | d8 | air |  |
| 9 | 58.691 | 2.7 | 1.84508 / 30.5 | element 5 |
| 10 | -161.939 | d10 | air |  |
| 11 | 140.944 | 3.61 | 1.55788 / 62.8 | element 6 |
| 12 | -29.748 | d12 | air |  |
| 13 | 26.535 | 1.2 | 1.84526 / 22.7 | element 7 |
| 14 | 18.771 | 4.34 | air |  |
| 15 | -14.378 | 1.2 | 1.83623 / 23.2 | element 8 |
| 16 | 40.864 | 5.48 | 1.62823 / 60.1 | element 9 |
| 17 | -24.271 | 0.2 | air |  |
| 18 | 251.937 | 6.09 | 1.54097 / 63.4 | element 10 |
| 19 | -23.896 | d19 | air |  |
| 20 | 39.378 | 4.16 | 1.84513 / 22.7 | element 11 |
| 21 | -764.975 | 11 | air |  |
| 22 | infinity | 24.2 | 1.5168 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.7 | mm | 0.0588 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 17.64 | mm | 0.0706 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
