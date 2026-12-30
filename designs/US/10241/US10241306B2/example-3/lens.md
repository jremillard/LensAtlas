# Telephoto lens, 18 elements, 392.037 mm, f/4.08

- lens: US10241306B2/example-3
- source: US10241306B2
- example: Example 3, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.037
- f_number: 4.08
- half_field_deg: 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Telephoto lens and image pickup apparatus
using the same". It has 18 elements and one aspheric surface. The focal length is 392.037 mm at
f/4.08, with a half field of 1.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 264.623 | 11.1 | 1.48749 / 70.23 | element 1, asphere |
| 2 | 20014.598 | 47.691 | air |  |
| 3 | 81.993 | 13 | 1.43875 / 94.66 | element 2 |
| 4 | 311.789 | 44.61 | air |  |
| 5 | 184.543 | 3.2 | 1.788 / 47.37 | element 3 |
| 6 | 50.778 | 10.6 | 1.43875 / 94.66 | element 4 |
| 7 | 294.443 | 1.286 | air |  |
| 8 | 93.447 | 9.8 | 1.43875 / 94.66 | element 5 |
| 9 | -128.595 | 2.9 | 1.755 / 52.32 | element 6 |
| 10 | 232.754 | 49.393 | air |  |
| 11 | 72.189 | 5.8 | 1.56732 / 42.82 | element 7 |
| 12 | -80.817 | 2 | 1.91082 / 35.25 | element 8 |
| 13 | -194.303 | 3 | air |  |
| 14 | infinity | 20.323 | air | stop |
| 15 | 657.445 | 2.079 | 1.8081 / 22.76 | element 9 |
| 16 | -100.323 | 0.792 | 1.713 / 53.87 | element 10 |
| 17 | 30.352 | 23.862 | air |  |
| 18 | 33.984 | 5.346 | 1.43875 / 94.66 | element 11 |
| 19 | -92.054 | 3.871 | air |  |
| 20 | 369.045 | 2.426 | 1.92286 / 20.88 | element 12 |
| 21 | -53.903 | 0.891 | 1.618 / 63.4 | element 13 |
| 22 | 23.158 | 3.881 | air |  |
| 23 | -36.33 | 0.891 | 1.6968 / 55.53 | element 14 |
| 24 | 46.784 | 3.277 | air |  |
| 25 | 56.274 | 7.96 | 1.74951 / 35.33 | element 15 |
| 26 | -23.449 | 1.782 | 1.92286 / 20.88 | element 16 |
| 27 | -79.583 | 0.297 | air |  |
| 28 | 59.359 | 8.544 | 1.61293 / 37 | element 17 |
| 29 | -27.503 | 2.277 | 1.92286 / 20.88 | element 18 |
| 30 | -47.248 | 34.684928 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1E-10 | -5E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.037 | mm | 1.57 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.678 | mm | 0.196 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
