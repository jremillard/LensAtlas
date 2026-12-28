# Camera lens, 17 elements, 8.179 mm, f/1.26

- lens: US9759899B2/example-2
- source: US9759899B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.179
- f_number: 1.26
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements with spherical surfaces only. The focal length is 8.179 mm at f/1.26, with a half field of
27.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.4221 | 1.6 | 2.001 / 25.46 | element 1 |
| 2 | 43.8804 | 8.5716 | 1.595 / 67.73 | element 2 |
| 3 | -368.22272 | 0.01 | air |  |
| 4 | 41.66604 | 5.4915 | 1.497 / 81.61 | element 3 |
| 5 | 127.26898 | 0.893 | air |  |
| 6 | infinity | 0.8 | 2.001 / 29.13 | element 4 |
| 7 | 16.66657 | 3.9715 | air |  |
| 8 | -63.79459 | 0.81 | 1.613 / 44.27 | element 5 |
| 9 | 18.79434 | 4.0947 | 2.104 / 17.02 | element 6 |
| 10 | -8212.2894 | 0.7811 | air |  |
| 11 | -59.19801 | 0.7501 | 2.104 / 17.02 | element 7 |
| 12 | infinity | 32.711 | air |  |
| 13 | -24.03893 | 0.7598 | 1.541 / 47.2 | element 8 |
| 14 | 39.44163 | 1.6081 | 2.003 / 19.32 | element 9 |
| 15 | 77.6292 | 5.367 | air |  |
| 16 | -73.78138 | 3.0345 | 1.9 / 37.37 | element 10 |
| 17 | -21.85199 | 1 | air |  |
| 18 | infinity | 2.5 | air | stop |
| 19 | 25.00013 | 2.8262 | 1.497 / 81.61 | element 11 |
| 20 | 100.87587 | 0.1 | air |  |
| 21 | 17.77167 | 5.0002 | 1.538 / 74.7 | element 12 |
| 22 | -80.59193 | 1.0156 | air |  |
| 23 | -26.70579 | 1 | 1.923 / 18.9 | element 13 |
| 24 | 83.67249 | 7.5002 | air |  |
| 25 | -137.73186 | 3.0774 | 2.003 / 19.32 | element 14 |
| 26 | -23.4714 | 0.1 | air |  |
| 27 | infinity | 1 | 1.752 / 25.05 | element 15 |
| 28 | 13.88882 | 2.0439 | air |  |
| 29 | 42.90561 | 2.5002 | 1.697 / 55.53 | element 16 |
| 30 | -42.90628 | 0.1 | air |  |
| 31 | 18.25938 | 3.1505 | 1.497 / 81.61 | element 17 |
| 32 | infinity | 0 | air |  |
| 33 | infinity | 4 | 1.516 / 64.05 |  |
| 34 | infinity | 10.077222 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.179 | mm | 0.0327 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
