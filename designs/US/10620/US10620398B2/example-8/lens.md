# Telephoto lens, 20 elements, 123.329 mm, f/2.88

- lens: US10620398B2/example-8
- source: US10620398B2
- example: Example 8, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 123.329
- f_number: 2.88
- half_field_deg: 6.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 20 elements with spherical
surfaces only. The focal length is 123.329 mm at f/2.88, with a half field of 6.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 322.62989 | 3.342 | 1.6398 / 34.47 | element 1 |
| 2 | -232.97033 | 0.312 | air |  |
| 3 | 181.56084 | 2.984 | 1.43875 / 94.66 | element 2 |
| 4 | -5167.85812 | 0.106 | air |  |
| 5 | 85.38361 | 3.76 | 1.43875 / 94.66 | element 3 |
| 6 | 335.57765 | 0.253 | air |  |
| 7 | 100.76426 | 4.08 | 1.762 / 40.1 | element 4 |
| 8 | -444.11595 | 1.4 | 2.001 / 29.13 | element 5 |
| 9 | 285.36259 | 4.471 | air |  |
| 10 | -302.45984 | 1.206 | 1.51633 / 64.14 | element 6 |
| 11 | 47.51145 | 28.674 | air |  |
| 12 | infinity | 2 | air | stop |
| 13 | 4237.25725 | 2.51 | 1.497 / 81.54 | element 7 |
| 14 | -113.27025 | 0.8 | 1.762 / 40.1 | element 8 |
| 15 | -882.2603 | 30.516 | air |  |
| 16 | 38.6851 | 3.992 | 1.43875 / 94.66 | element 9 |
| 17 | -325.16376 | 0.1 | air |  |
| 18 | 45.93988 | 1.011 | 1.7495 / 35.33 | element 10 |
| 19 | 21.19752 | 5.149 | 1.497 / 81.54 | element 11 |
| 20 | -5376.62543 | 2.2 | air |  |
| 21 | 282.05963 | 1.059 | 1.84666 / 23.78 | element 12 |
| 22 | 30.29178 | 1.601 | air |  |
| 23 | 41.98925 | 3.883 | 1.6968 / 55.53 | element 13 |
| 24 | -205.20952 | 3.04 | air |  |
| 25 | 358.55402 | 0.96 | 1.755 / 52.32 | element 14 |
| 26 | 16.9782 | 2.826 | 2.001 / 29.13 | element 15 |
| 27 | 25.00983 | 3.2 | air |  |
| 28 | -85 | 1.5 | 1.62041 / 60.29 | element 16 |
| 29 | 165 | 4.512 | air |  |
| 30 | -55.76745 | 0.91 | 1.59522 / 67.73 | element 17 |
| 31 | 58.04073 | 4.5 | 2.00069 / 25.46 | element 18 |
| 32 | -59.72944 | 2.072 | air |  |
| 33 | 37.74873 | 6.5 | 1.6968 / 55.53 | element 19 |
| 34 | -61.19939 | 4 | air |  |
| 35 | -50.50293 | 1.25 | 2.001 / 29.13 | element 20 |
| 36 | 422.78645 | 29.048 | air |  |
| 37 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 38 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.329 | mm | 0.493 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
