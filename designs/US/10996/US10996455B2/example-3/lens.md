# Zoom lens, 10 elements, 1.049 to 1.334 mm, f/3.62 to 3.96

- lens: US10996455B2/example-3
- source: US10996455B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 1.049 to 1.334
- f_number: 3.62 to 3.96
- half_field_deg: 40.05
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Objective optical system, image pickup
apparatus, and endoscope". It has 10 elements with spherical surfaces only. The focal length is
1.049 to 1.334 mm at f/3.62 to 3.96, with a half field of 40.05 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d9 | d10 | d13 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.049 | 3.615 | 40.05 | 0.9606 | 0.1884 | 0.3962 | 0.6377 | -0.050535 |
| 2 | 1.334 | 3.956 | 40.05 | 0.0697 | 1.0793 | 0.7026 | 0.3313 | -0.476086 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815 / 40.76 | element 1 |
| 2 | 1.317 | 1.176 | air |  |
| 3 | -7.4132 | 0.797 | 1.51825 / 64.14 | element 2 |
| 4 | -2.3089 | 0.374 | air |  |
| 5 | -1.9522 | 0.542 | 1.72733 / 29.23 | element 3 |
| 6 | 11.8496 | 0.723 | 1.77621 / 49.6 | element 4 |
| 7 | -2.5443 | d7 | air |  |
| 8 | 2.981 | 0.718 | 1.59667 / 35.31 | element 5 |
| 9 | -24.2805 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -5.8402 | 0.44 | 1.70442 / 30.13 | element 6 |
| 12 | 25.1198 | 0.4585 | 1.48915 / 70.23 | element 7 |
| 13 | 2.9224 | d13 | air |  |
| 14 | 3.8937 | 0.766 | 1.77621 / 49.6 | element 8 |
| 15 | -17.1962 | 0.032 | air |  |
| 16 | 2.6593 | 1.358 | 1.69979 / 55.53 | element 9 |
| 17 | -2.7452 | 0.4785 | 1.97189 / 17.47 | element 10 |
| 18 | 88.9617 | 0.382 | air |  |
| 19 | infinity | 0.45 | 1.51825 / 64.14 |  |
| 20 | infinity | 0.6586 | air |  |
| 21 | infinity | 0.55 | 1.56606 / 60.67 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.049 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.05 deg, position 1 | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 1.334 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 0.66704). The patent means something else, or the number was misread.
