# Zoom lens, 14 elements, 3.35 to 37.88 mm, f/1.85 to 3.5

- lens: US8526121B2/example-5
- source: US8526121B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 37.88
- f_number: 1.85 to 3.5
- half_field_deg: 42.12 to 4.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus equipped
with zoom lens". It has 14 elements and 7 aspheric surfaces. The focal length is 3.35 to 37.88 mm at
f/1.85 to 3.5, with a half field of 42.12 to 4.57 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d17 | d18 | d24 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.35 | 1.85 | 42.12 | 0.5 | 32.1 | 11.77 | 2.32 | 3.97 |
| 2 | 20.17 | 3.07 | 8.54 | 22.47 | 10.13 | 2.62 | 13.35 | 2.1 |
| 3 | 37.88 | 3.5 | 4.57 | 30.32 | 2.28 | 4.88 | 11.93 | 1.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -45.656 | 0.9 | 2.0006 / 25.5 | element 1 |
| 2 | 45.594 | 1.13 | air |  |
| 3 | 50.301 | 4.21 | 1.52679 / 75 | element 2 |
| 4 | -47.611 | 0.18 | air |  |
| 5 | 2172.727 | 0.55 | 1.85258 / 22.8 | element 3 |
| 6 | 90.235 | 3.55 | 1.99334 / 26 | element 4 |
| 7 | -76.694 | 0.18 | air |  |
| 8 | 52.391 | 2.87 | 1.883 / 40.8 | element 5 |
| 9 | -147.508 | d9 | air |  |
| 10 | 228.099 | 0.7 | 1.91554 / 28.7 | element 6 |
| 11 | 7.638 | 3.75 | air |  |
| 12 | -11.76 | 1 | 1.883 / 40.8 | element 7, asphere |
| 13 | -66.035 | 0.86 | air | asphere |
| 14 | -39.761 | 0.6 | 1.5773 / 40.1 | element 8 |
| 15 | -195.558 | 1.03 | air |  |
| 16 | 2922.226 | 2.01 | 2.0006 / 25.5 | element 9 |
| 17 | -15.808 | d17 | air |  |
| 18 | infinity | d18 | air | stop |
| 19 | 11.037 | 3.89 | 1.55332 / 71.7 | element 10, asphere |
| 20 | -32.257 | 8.55 | air | asphere |
| 21 | -495.353 | 0.23 | 1.79143 / 21.6 | element 11 |
| 22 | 6.397 | 0.95 | air |  |
| 23 | 9.687 | 3.45 | 1.72685 / 54.8 | element 12, asphere |
| 24 | -100 | d24 | air | asphere |
| 25 | -66.101 | 3.89 | 1.80205 / 46.4 | element 13, asphere |
| 26 | -5.051 | 1.1 | 1.77529 / 22.2 | element 14 |
| 27 | -7.71 | d27 | air |  |
| 28 | infinity | 0.5 | 1.5168 / 64.2 | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -6.81331E-05 | -3.65398E-07 | 1.91682E-08 |
| 13 | 0 | -1.3961E-04 | 0 | 0 |
| 19 | 0.011557 | -6.40872E-05 | -6.72903E-08 | -2.87431E-09 |
| 20 | 0 | 7.35012E-05 | -3.75867E-08 | 0 |
| 23 | 0.774399 | 4.93278E-05 | 0 | 0 |
| 24 | 0 | 1.22558E-05 | -5.51779E-07 | 0 |
| 25 | 0 | -1.01364E-03 | -1.09648E-05 | -2.42048E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.35 | mm | 0.0134 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 42.12 deg, position 1 | 3.03 | mm | 0.0606 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 20.17 | mm | 0.0807 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 8.54 deg, position 2 | 3.03 | mm | 0.0606 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 37.88 | mm | 0.152 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.57 deg, position 3 | 3.03 | mm | 0.0606 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful values** `ih_1` (calculated 2.59104), `ih_2` (calculated 3.16506), `ih_3` (calculated
  3.11044): the printed height is that without distortion.
