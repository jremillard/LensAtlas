# Telephoto lens, 19 elements, 489.999 mm, f/4.08

- lens: US10241306B2/example-4
- source: US10241306B2
- example: Example 4, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 489.999
- f_number: 4.08
- half_field_deg: 1.25
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 19 elements with spherical surfaces only. The focal length is 489.999 mm at
f/4.08, with a half field of 1.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 199.588 | 13.5 | 1.48749 / 70.23 | element 1 |
| 2 | 1212.097 | 35 | air |  |
| 3 | 95.779 | 16.6 | 1.43875 / 94.66 | element 2 |
| 4 | 343.469 | 21.004 | air |  |
| 5 | 168.922 | 3.5 | 1.7725 / 49.6 | element 3 |
| 6 | 63.825 | 16.5 | 1.43875 / 94.66 | element 4 |
| 7 | 388.34 | 2.155 | air |  |
| 8 | 116.181 | 13 | 1.43875 / 94.66 | element 5 |
| 9 | -305.996 | 3 | 1.6935 / 53.21 | element 6 |
| 10 | 199.464 | 66.671 | air |  |
| 11 | 165.749 | 8 | 1.6727 / 32.1 | element 7 |
| 12 | -104.011 | 4 | 1.91082 / 35.25 | element 8 |
| 13 | -6747.942 | 5.65 | air |  |
| 14 | infinity | 16.65 | air | stop |
| 15 | 391.8 | 2.2 | 1.8081 / 22.76 | element 9 |
| 16 | -88.303 | 0.9 | 1.7725 / 49.6 | element 10 |
| 17 | 37.564 | 25.39 | air |  |
| 18 | 34.19 | 1 | 1.92286 / 20.88 | element 11 |
| 19 | 26.923 | 5 | 1.48749 / 70.23 | element 12 |
| 20 | -161.657 | 3.6 | air |  |
| 21 | 122.039 | 3.1 | 1.8081 / 22.76 | element 13 |
| 22 | -52.683 | 0.9 | 1.6968 / 55.53 | element 14 |
| 23 | 22.975 | 4.632 | air |  |
| 24 | -38.276 | 0.9 | 1.741 / 52.64 | element 15 |
| 25 | 196.791 | 3.892 | air |  |
| 26 | 48.16 | 7.801 | 1.56732 / 42.82 | element 16 |
| 27 | -22.764 | 2.5 | 1.92286 / 20.88 | element 17 |
| 28 | -35.997 | 10.3 | air |  |
| 29 | 46.777 | 5.9 | 1.738 / 32.26 | element 18 |
| 30 | -91.048 | 2.3 | 1.92286 / 20.88 | element 19 |
| 31 | 167.052 | 32.942013 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 489.999 | mm | 1.96 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 32.939 | mm | 0.245 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
