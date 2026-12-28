# Wide-angle lens, 10 elements, 12.36 mm, f/4.1

- lens: US9341825B2/example-3
- source: US9341825B2
- example: Example 3, TABLE-US-00007 in text.md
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
| 1 | 40.46 | 3.352 | 1.7725 / 49.6 | element 1 |
| 2 | 13.816 | 8.191 | air |  |
| 3 | 881.987 | 2.964 | 1.8045 / 39.6 | element 2, asphere |
| 4 | 14.678 | 4.677 | air | asphere |
| 5 | 37.699 | 3 | 1.84666 / 23.8 | element 3 |
| 6 | 654.674 | 15.689 | air |  |
| 7 | 39.542 | 0.8 | 1.84666 / 23.8 | element 4 |
| 8 | 29.233 | 3 | 1.54814 / 45.8 | element 5 |
| 9 | -64.786 | 12.741 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 13.938 | 2 | 1.497 / 81.6 | element 6 |
| 12 | 46.828 | 5.971 | air |  |
| 13 | 16.096 | 2.4 | 1.48749 / 70.4 | element 7 |
| 14 | -21.177 | 0.8 | air |  |
| 15 | -15.876 | 1.2 | 1.79952 / 42.2 | element 8 |
| 16 | 12.219 | 6.671 | 1.48749 / 70.4 | element 9 |
| 17 | -12.135 | 1 | air |  |
| 18 | -16.671 | 1.5 | 1.7725 / 49.6 | element 10 |
| 19 | -29.185 | 22.062875 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.4781E-05 | -2.6604E-07 | 1.43137E-09 | -3.59785E-12 |
| 4 | 0 | -3.27993E-05 | -4.89322E-07 | 1.98776E-09 | -9.74853E-12 |
| 19 | 0 | 5.92566E-05 | 2.67946E-07 | 2.10245E-10 | -9.49002E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.36 | mm | 0.0494 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
