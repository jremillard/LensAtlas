# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9612424B2/example-2
- source: US9612424B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 33.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
33.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.693126 | 0.2534 | 1.71299 / 53.87 | element 1 |
| 2 | 19.942578 | 0.008 | air |  |
| 3 | 2.360785 | 0.0881 | 1.618 / 63.33 | element 2 |
| 4 | 0.851096 | 0.4962 | air |  |
| 5 | 2.27808 | 0.064 | 1.59522 / 67.74 | element 3 |
| 6 | 1.059824 | 0.3739 | air |  |
| 7 | -0.971602 | 0.058 | 1.80809 / 22.76 | element 4 |
| 8 | 7.419291 | 0.1345 | air |  |
| 9 | -87.481333 | 0.2841 | 1.883 / 40.76 | element 5 |
| 10 | -1.266124 | 0.008 | air |  |
| 11 | 2.255727 | 0.2103 | 1.84661 / 23.78 | element 6 |
| 12 | -16.55395 | 0.3833 | air |  |
| 13 | 1.898081 | 0.2886 | 1.56908 / 71.3 | element 7 |
| 14 | -1.033001 | 0.048 | 1.53172 / 48.84 | element 8 |
| 15 | 1.224501 | 0.2491 | air |  |
| 16 | infinity | 0.2635 | air | stop |
| 17 | 17.615806 | 0.1133 | 1.84661 / 23.78 | element 9 |
| 18 | -5.172735 | 0.0517 | air |  |
| 19 | -6.73554 | 0.056 | 1.883 / 40.76 | element 10 |
| 20 | 0.995333 | 0.265 | 1.603 / 65.44 | element 11 |
| 21 | -1.620938 | 0.0812 | air |  |
| 22 | -0.843662 | 0.048 | 1.8 / 29.84 | element 12 |
| 23 | -1.181843 | 0.008 | air |  |
| 24 | -332.532646 | 0.3624 | 1.497 / 81.54 | element 13 |
| 25 | -0.785537 | 0.0721 | 1.84661 / 23.78 | element 14 |
| 26 | -1.214192 | 0.008 | air |  |
| 27 | 2147.483648 | 0.2521 | 1.883 / 40.76 | element 15 |
| 28 | -1.620612 | 0.008 | air |  |
| 29 | -2.226231 | 0.06 | 1.62004 / 36.26 | element 16 |
| 30 | -4.752005 | 0.2001 | air |  |
| 31 | infinity | 0.0921 | 1.51633 / 64.14 |  |
| 32 | infinity | 1.1201 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
