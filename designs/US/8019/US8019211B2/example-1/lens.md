# Zoom lens, 15 elements, 7.204 to 13.607 mm, f/4.05

- lens: US8019211B2/example-1
- source: US8019211B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.204 to 13.607
- f_number: 4.05
- half_field_deg: 33.18
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 15 elements and 2 aspheric surfaces. The focal length is 7.204
to 13.607 mm at f/4.05, with a half field of 33.18 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d13 | d14 | d22 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 7.2035 | 4.05159 | 33.1781 | 4.6119 | 22.8402 | 4.1081 | 6.573 | 1.4352 | 15.378436 |
| 2 | 9.9014 | 4.05132 | 33.1781 | 5.0002 | 11.3397 | 4.5451 | 4.341 | 5.6908 | 15.379741 |
| 3 | 13.6074 | 4.05095 | 33.1781 | 5.1228 | 3.8203 | 4.5451 | 2.9031 | 11.0038 | 15.380345 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.3815 | 2 | 1.8042 / 46.5 | element 1 |
| 2 | 18 | 5.6038 | air |  |
| 3 | 27.5195 | 2 | 1.8047 / 41 | element 2 |
| 4 | 15.7788 | 4.7815 | air |  |
| 5 | 38.0135 | 1.2 | 1.8042 / 46.5 | element 3 |
| 6 | 16.2764 | d6 | air |  |
| 7 | -164.6434 | 1.2 | 1.54811 / 63.4 | element 4 |
| 8 | 28.2432 | 0.2 | air |  |
| 9 | 17.9873 | 2.4342 | 1.84666 / 23.8 | element 5 |
| 10 | 26.4606 | d10 | air |  |
| 11 | 62.3067 | 2.1942 | 1.64437 / 40 | element 6, asphere |
| 12 | -11.8084 | 1.025 | 1.7058 / 38.8 | element 7 |
| 13 | -25.9351 | d13 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 79.2053 | 0.7 | 1.84666 / 23.8 | element 8 |
| 16 | 17.2334 | 3.3196 | 1.54985 / 46.2 | element 9 |
| 17 | -18.0146 | 1.6006 | air |  |
| 18 | -9.0093 | 0.8 | 1.50808 / 68.3 | element 10 |
| 19 | 229.7473 | 3.4147 | 1.497 / 81.6 | element 11 |
| 20 | -10.9634 | 0.2 | air |  |
| 21 | 64.9817 | 2.6155 | 1.497 / 81.6 | element 12 |
| 22 | -30.5205 | d22 | air |  |
| 23 | 49.0689 | 2.1615 | 1.497 / 81.6 | element 13 |
| 24 | -93.0523 | 1 | 1.79424 / 35.1 | element 14 |
| 25 | 15.6752 | 1.6143 | air |  |
| 26 | 30.4063 | 3.5468 | 1.525 / 70.3 | element 15 |
| 27 | -27.755 | d27 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0 | -2.20089E-05 | 3.94487E-07 | -1.20833E-08 | 0 |
| 27 | 0 | 2.10214E-05 | 3.03842E-07 | -5.1002E-09 | 3.0351E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.2035 | mm | 0.0288 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.37896 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 33.1781 deg, position 1 | 10.815 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.9014 | mm | 0.0396 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 15.38038 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.6074 | mm | 0.0544 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 15.38118 | mm | 0.0615 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 4.37402). The patent means something else, or the number was misread.
