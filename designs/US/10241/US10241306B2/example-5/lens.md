# Telephoto lens, 18 elements, 440.935 mm, f/4.28

- lens: US10241306B2/example-5
- source: US10241306B2
- example: Example 5, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 440.935
- f_number: 4.28
- half_field_deg: 1.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements with spherical surfaces only. The focal length is 440.935 mm at
f/4.28, with a half field of 1.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 215.266 | 11.5 | 1.48749 / 70.23 | element 1 |
| 2 | 1535.372 | 37.578 | air |  |
| 3 | 88.716 | 14.158 | 1.43875 / 94.66 | element 2 |
| 4 | 424.474 | 37.426 | air |  |
| 5 | 203.983 | 3.546 | 1.755 / 52.32 | element 3 |
| 6 | 54.116 | 12.142 | 1.43875 / 94.66 | element 4 |
| 7 | 324.512 | 4.778 | air |  |
| 8 | 97.727 | 9.879 | 1.43875 / 94.66 | element 5 |
| 9 | -150.126 | 2.8 | 1.6968 / 55.53 | element 6 |
| 10 | 150.668 | 70.467 | air |  |
| 11 | 78.749 | 6.236 | 1.57099 / 50.8 | element 7 |
| 12 | -91 | 2 | 1.883 / 40.76 | element 8 |
| 13 | -259.795 | 3.901 | air |  |
| 14 | infinity | 20.308 | air | stop |
| 15 | 657.445 | 2.079 | 1.8081 / 22.76 | element 9 |
| 16 | -100.323 | 0.792 | 1.713 / 53.87 | element 10 |
| 17 | 30.352 | 23.879 | air |  |
| 18 | 33.984 | 5.346 | 1.43875 / 94.66 | element 11 |
| 19 | -92.054 | 3.871 | air |  |
| 20 | 369.045 | 2.426 | 1.92286 / 20.88 | element 12 |
| 21 | -53.903 | 0.891 | 1.618 / 63.4 | element 13 |
| 22 | 23.158 | 3.881 | air |  |
| 23 | -36.33 | 0.891 | 1.6968 / 55.53 | element 14 |
| 24 | 46.784 | 3.277 | air |  |
| 25 | 44.502 | 7.96 | 1.65412 / 39.68 | element 15 |
| 26 | -27.295 | 1.782 | 1.92286 / 20.88 | element 16 |
| 27 | -57.477 | 0.297 | air |  |
| 28 | 52.024 | 8.544 | 1.56732 / 42.82 | element 17 |
| 29 | -26.618 | 2.277 | 1.92286 / 20.88 | element 18 |
| 30 | -51.051 | 34.262957 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 440.935 | mm | 1.76 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.255 | mm | 0.22 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
