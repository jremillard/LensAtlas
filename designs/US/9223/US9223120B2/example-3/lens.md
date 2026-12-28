# Telephoto lens, 12 elements, 1 mm, f/2.65

- lens: US9223120B2/example-3
- source: US9223120B2
- example: Example 3, TABLE-US-00005 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.65
- half_field_deg: 5.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 1 mm at f/2.65, with a half field
of 5.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 5.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.02857 | 1.48749 / 70.23 | element 1 |
| 2 | -1.71461 | 0.00057 | air |  |
| 3 | 0.796385 | 0.0571 | 1.497 / 81.54 | element 2 |
| 4 | -0.759012 | 0.00571 | air |  |
| 5 | -0.731945 | 0.01143 | 1.788 / 47.37 | element 3 |
| 6 | -4.617092 | 0.00057 | air |  |
| 7 | 0.341049 | 0.06397 | 1.497 / 81.54 | element 4 |
| 8 | -3.863065 | 0.08719 | air |  |
| 9 | -1.924876 | 0.01149 | 1.48749 / 70.23 | element 5 |
| 10 | 0.194502 | 0.05408 | 1.497 / 81.54 | element 6 |
| 11 | -2.320804 | 0.01196 | air |  |
| 12 | -0.949617 | 0.00846 | 1.51742 / 52.43 | element 7 |
| 13 | 0.213237 | 0.07295 | air |  |
| 14 | infinity | 0.07574 | air | stop |
| 15 | 0.279702 | 0.03409 | 1.43875 / 94.93 | element 8 |
| 16 | -1.277792 | 0.02771 | air |  |
| 17 | -1.541299 | 0.05715 | 1.8 / 29.84 | element 9 |
| 18 | -0.509157 | 0.05665 | air |  |
| 19 | -0.567927 | 0.01143 | 1.6968 / 55.53 | element 10 |
| 20 | 0.184689 | 0.12871 | air |  |
| 21 | 0.274803 | 0.06603 | 1.6968 / 55.53 | element 11 |
| 22 | -0.183191 | 0.00857 | 1.67003 / 47.23 | element 12 |
| 23 | 2147.483648 | 0.05715 | air |  |
| 24 | infinity | 0.01314 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.08275 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
