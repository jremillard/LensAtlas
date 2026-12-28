# Telephoto lens, 18 elements, 87.411 mm, f/2.88

- lens: US10620398B2/example-6
- source: US10620398B2
- example: Example 6, TABLE-US-00011 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.411
- f_number: 2.88
- half_field_deg: 8.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 18 elements with spherical
surfaces only. The focal length is 87.411 mm at f/2.88, with a half field of 8.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 8.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -42613.46503 | 1.81 | 2.001 / 29.13 | element 1 |
| 2 | 150.43643 | 5.75 | 1.59522 / 67.73 | element 2 |
| 3 | -108.7566 | 0.2 | air |  |
| 4 | 199.50954 | 3.75 | 1.53775 / 74.7 | element 3 |
| 5 | -281.05458 | 0.2 | air |  |
| 6 | 65.14853 | 3.335 | 1.72916 / 54.68 | element 4 |
| 7 | 208.4173 | 4.506 | air |  |
| 8 | -139.92608 | 2.51 | 1.92286 / 18.9 | element 5 |
| 9 | -79.38194 | 1.35 | 1.58313 / 59.37 | element 6 |
| 10 | 50.15777 | 29.108 | air |  |
| 11 | infinity | 32.235 | air | stop |
| 12 | 39.10458 | 3.044 | 1.43875 / 94.66 | element 7 |
| 13 | -153044.33907 | 0.1 | air |  |
| 14 | 45.96229 | 1.09 | 1.7495 / 35.33 | element 8 |
| 15 | 21.09491 | 4.981 | 1.497 / 81.54 | element 9 |
| 16 | -128.19535 | 3.257 | air |  |
| 17 | -37.41229 | 1.06 | 1.92286 / 18.9 | element 10 |
| 18 | -77.84992 | 3.5 | 1.6968 / 55.53 | element 11 |
| 19 | -35.01559 | 2 | air |  |
| 20 | -588.62842 | 1.03 | 1.717 / 47.93 | element 12 |
| 21 | 16.84164 | 3.1 | 2.00069 / 25.46 | element 13 |
| 22 | 25.72039 | 3 | air |  |
| 23 | -158.81605 | 1.5 | 1.65844 / 50.88 | element 14 |
| 24 | 126.96715 | 4 | air |  |
| 25 | -40.69795 | 1.09 | 1.79952 / 42.22 | element 15 |
| 26 | 49.18899 | 6 | 2.001 / 29.13 | element 16 |
| 27 | -38.64632 | 0.1 | air |  |
| 28 | 45.72938 | 5.1 | 1.755 / 52.32 | element 17 |
| 29 | -85.05582 | 4 | air |  |
| 30 | -40.5714 | 1.15 | 1.92286 / 18.9 | element 18 |
| 31 | -133.57024 | 28.411 | air |  |
| 32 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 33 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.411 | mm | 0.35 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
