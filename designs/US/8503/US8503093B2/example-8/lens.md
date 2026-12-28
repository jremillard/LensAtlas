# Zoom lens, 6 elements, 3.63 to 17.11 mm, f/2.75 to 7.05

- lens: US8503093B2/example-8
- source: US8503093B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.63 to 17.11
- f_number: 2.75 to 7.05
- half_field_deg: 43.28 to 10.76
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing zoom lens". It has 6 elements and 4 aspheric surfaces. The focal length is 3.63 to
17.11 mm at f/2.75 to 7.05, with a half field of 43.28 to 10.76 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.63 | 2.75 | 43.28 | 10.163 | 2.602 | 0.762873 |
| 2 | 7.88 | 4.1 | 22.51 | 3.389 | 6.726 | 0.761897 |
| 3 | 17.11 | 7.05 | 10.76 | 0.269 | 15.678 | 0.75821 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1000 | 0.7 | 1.755 / 52.3 | element 1 |
| 2 | 4.1278 | 1.3 | air |  |
| 3 | 9.0001 | 1.65 | 1.6215 / 24.9 | element 2, asphere |
| 4 | 38.3933 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.3229 | 1.4 | 1.49589 / 82.2 | element 3, asphere |
| 7 | -8.4553 | 0.1 | air | conic |
| 8 | 3.8877 | 1.25 | 1.816 / 45.6 | element 4 |
| 9 | 27.1204 | 0.4 | 1.85026 / 32.4 | element 5 |
| 10 | 2.3579 | d10 | air |  |
| 11 | -78.9226 | 1.6 | 1.5311 / 56 | element 6 |
| 12 | -7.2924 | 1.706 | air | asphere |
| 13 | infinity | 0.71 | 1.5168 / 64.1 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 4.402 | -5.0579E-04 | -1.3041E-04 | 7.0122E-06 | 1.304E-09 |
| 4 | 0 | -9.5363E-04 | -8.6402E-05 | 5.5133E-06 | 5.3923E-08 |
| 6 | -0.757 | -8.6187E-04 | 0 | 0 | 0 |
| 7 | -3.5 | 0 | 0 | 0 | 0 |
| 12 | 0 | 1.0246E-03 | -4.4886E-05 | 1.3988E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.63 | mm | 0.0145 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.28 deg, position 1 | 2.85 | mm | 0.057 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 7.88 | mm | 0.0315 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.51 deg, position 2 | 3.25 | mm | 0.065 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 17.11 | mm | 0.0684 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 10.76 deg, position 3 | 3.25 | mm | 0.065 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
