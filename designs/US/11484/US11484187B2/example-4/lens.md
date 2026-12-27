# Zoom lens, 9 elements, 1.03 to 1.16 mm, f/5.39 to 5.82

- lens: US11484187B2/example-4
- source: US11484187B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.03 to 1.16
- f_number: 5.39 to 5.82
- half_field_deg: 33.15
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Endoscope objective optical system". It has 9
elements with spherical surfaces only. The focal length is 1.03 to 1.16 mm at f/5.39 to 5.82, with a
half field of 33.15 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d23 |
|---|---|---|---|---|---|---|
| 1 | 1.03 | 5.39 | not given | 0.23 | 0.547 | -0.085207 |
| 2 | 1.16 | 5.82 | 33.15 | 0.52 | 0.257 | -0.368355 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.77066 / 71.8 | element 1 |
| 2 | 0.8299 | 0.473 | air |  |
| 3 | -3.5356 | 0.3 | 2.01169 / 28.1 | element 2 |
| 4 | 1.3737 | 0.7 | 1.75844 / 52.1 | element 3 |
| 5 | -1.8531 | 0.06 | air |  |
| 6 | 2.312 | 0.75 | 1.88815 / 40.5 | element 4 |
| 7 | -2.6375 | d7 | air |  |
| 8 | -4.9521 | 0.498 | 2.01169 / 28.1 | element 5 |
| 9 | infinity | 0 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | 0.4 | 2.01169 / 28.3 | element 6 |
| 12 | 1.8571 | d12 | air |  |
| 13 | 2.4588 | 0.633 | 1.88815 / 40.5 | element 7 |
| 14 | -4.6447 | 0.06 | air |  |
| 15 | 1.7303 | 0.745 | 1.69979 / 55.3 | element 8 |
| 16 | -1.2308 | 0.3 | 2.01169 / 28.1 | element 9 |
| 17 | 8.1714 | 0.1 | air |  |
| 18 | infinity | 0.3 | 1.523 / 65.1 |  |
| 19 | infinity | 0.197 | air |  |
| 20 | infinity | 0.6 | 1.51825 / 64.1 |  |
| 21 | infinity | 0.02 | 1.515 / 64 |  |
| 22 | infinity | 0.5 | 1.6135 / 50.5 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.03 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.16 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
