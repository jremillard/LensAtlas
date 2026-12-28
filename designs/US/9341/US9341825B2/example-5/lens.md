# Wide-angle lens, 10 elements, 12.36 mm, f/4.1

- lens: US9341825B2/example-5
- source: US9341825B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.36
- f_number: 4.1
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and photographing
apparatus including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 12.36
mm at f/4.1, with a half field of 51.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.537 | 3 | 1.83481 / 42.72 | element 1 |
| 2 | 12.683 | 8.11 | air |  |
| 3 | 3231.806 | 1.7 | 1.7725 / 49.62 | element 2, asphere |
| 4 | 14.805 | 4.5 | air | asphere |
| 5 | 33.642 | 3.21 | 1.84666 / 23.78 | element 3 |
| 6 | 374.122 | 14.244 | air |  |
| 7 | 26.177 | 1 | 1.84666 / 23.78 | element 4 |
| 8 | 15.716 | 4 | 1.60342 / 38.01 | element 5 |
| 9 | -230.085 | 12.668 | air |  |
| 10 | infinity | 2.5 | air | stop |
| 11 | 14.289 | 3 | 1.497 / 81.61 | element 6 |
| 12 | 304.443 | 2.55 | air |  |
| 13 | 19.022 | 2.4 | 1.48749 / 70.44 | element 7 |
| 14 | -33.561 | 1.2 | air |  |
| 15 | -20.891 | 1.2 | 1.883 / 40.8 | element 8 |
| 16 | 14.528 | 6.5 | 1.48749 / 70.44 | element 9 |
| 17 | -15.186 | 1 | air |  |
| 18 | -22.568 | 1.5 | 1.7725 / 49.62 | element 10 |
| 19 | -38.034 | 21.631377 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.82208E-05 | -1.70632E-07 | 7.83184E-10 | -2.30535E-12 |
| 4 | 0 | -3.54777E-05 | -2.90803E-07 | 4.57762E-11 | -6.09647E-12 |
| 19 | 0 | 6.71962E-05 | 3.58213E-07 | -3.76745E-11 | 1.81612E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.36 | mm | 0.0494 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
