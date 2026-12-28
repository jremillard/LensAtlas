# Wide-angle lens, 14 elements, 1 mm, f/2

- lens: US9164261B2/example-3
- source: US9164261B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 45.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM CORPORATION from the patent "Super wide angle lens and imaging
apparatus". It has 14 elements with spherical surfaces only. The focal length is 1 mm at f/2, with a
half field of 45.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.306968 | 0.4315 | 1.788 / 47.37 | element 1 |
| 2 | 7.647596 | 0.0084 | air |  |
| 3 | 2.768525 | 0.1014 | 1.62041 / 60.29 | element 2 |
| 4 | 1.227372 | 0.4262 | air |  |
| 5 | 5.60781 | 0.08 | 1.84666 / 23.78 | element 3 |
| 6 | 1.188096 | 0.4781 | air |  |
| 7 | -2.756411 | 1.2274 | 1.48749 / 70.23 | element 4 |
| 8 | -2.18579 | 0.0112 | air |  |
| 9 | 1.775367 | 0.073 | 1.60738 / 56.81 | element 5 |
| 10 | 1.109011 | 0.1545 | air |  |
| 11 | 2.372777 | 0.8005 | 1.69895 / 30.13 | element 6 |
| 12 | 52.532386 | 0.2285 | air |  |
| 13 | infinity | 0.2431 | air | stop |
| 14 | -2.648723 | 0.0751 | 1.804 / 46.57 | element 7 |
| 15 | 1.395202 | 0.4398 | 1.6668 / 33.05 | element 8 |
| 16 | -3.343522 | 0.0427 | air |  |
| 17 | 2.839179 | 0.416 | 1.497 / 81.54 | element 9 |
| 18 | -1.627656 | 0.2135 | air |  |
| 19 | 2.122874 | 0.4002 | 1.497 / 81.54 | element 10 |
| 20 | -1.590514 | 0.0374 | 1.6727 / 32.1 | element 11 |
| 21 | -8.934843 | 0.1172 | air |  |
| 22 | 2.345081 | 0.056 | 1.8044 / 39.59 | element 12 |
| 23 | 1.22924 | 0.2091 | air |  |
| 24 | 2.272133 | 0.587 | 1.58913 / 61.14 | element 13 |
| 25 | -1.047162 | 0.056 | 1.72825 / 28.46 | element 14 |
| 26 | -9.46224 | 0.2668 | air |  |
| 27 | infinity | 0.1227 | 1.51633 / 64 |  |
| 28 | infinity | 1.1605 | air | to the image |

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
