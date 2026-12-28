# Telephoto lens, 12 elements, 100 mm, f/1.91

- lens: US9423592B2/example-1
- source: US9423592B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.91
- half_field_deg: 6.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 12 elements with spherical surfaces only. The focal length is 100 mm at f/1.91, with a half
field of 6.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.5564 | 8 | 1.58913 / 61.14 | element 1 |
| 2 | -353.1144 | 0.3 | air |  |
| 3 | 50.3779 | 8.6 | 1.497 / 81.54 | element 2 |
| 4 | -190.8274 | 2.21 | 1.71299 / 53.87 | element 3 |
| 5 | 100.6451 | 4.37 | air |  |
| 6 | 1758.5215 | 2.22 | 1.51742 / 52.43 | element 4 |
| 7 | 24.2843 | 9.4 | 1.497 / 81.54 | element 5 |
| 8 | 272.0234 | 1.71 | air |  |
| 9 | 32.8432 | 1.7 | 1.51742 / 52.43 | element 6 |
| 10 | 21.7228 | 8.21 | air |  |
| 11 | infinity | 5.58 | air | stop |
| 12 | -34.7794 | 1.96 | 1.48749 / 70.45 | element 7 |
| 13 | 22.4549 | 8.55 | 1.497 / 81.54 | element 8 |
| 14 | -51.5312 | 1.96 | air |  |
| 15 | 57.2476 | 4.89 | 1.51633 / 64.14 | element 9 |
| 16 | -67.3657 | 0.74 | air |  |
| 17 | 39.191 | 8.13 | 1.85026 / 32.27 | element 10 |
| 18 | 20.1195 | 5.48 | air |  |
| 19 | -47.7619 | 1.16 | 1.43875 / 94.93 | element 11 |
| 20 | 40.6835 | 5.34 | air |  |
| 21 | 36.5819 | 3.6 | 1.72916 / 54.68 | element 12 |
| 22 | -106.1727 | 19.53 | air |  |
| 23 | infinity | 1.93 | 1.51633 / 64.14 |  |
| 24 | infinity | 4.39 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 24.52 | mm | 0.0981 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
