# Telephoto lens, 18 elements, 121.123 mm, f/2.88

- lens: US10620398B2/example-2
- source: US10620398B2
- example: Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 121.123
- f_number: 2.88
- half_field_deg: 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 18 elements with spherical
surfaces only. The focal length is 121.123 mm at f/2.88, with a half field of 6.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 326.04159 | 3.641 | 1.6398 / 34.47 | element 1 |
| 2 | -271.96452 | 0.37 | air |  |
| 3 | 174.68802 | 3.749 | 1.43875 / 94.66 | element 2 |
| 4 | -6330.50491 | 0.257 | air |  |
| 5 | 80.09024 | 3.939 | 1.43875 / 94.66 | element 3 |
| 6 | 369.03242 | 0.1 | air |  |
| 7 | 95.4543 | 4.207 | 1.762 / 40.1 | element 4 |
| 8 | -413.88937 | 1.4 | 2.001 / 29.13 | element 5 |
| 9 | 295.92216 | 4.443 | air |  |
| 10 | -301.782 | 1.2 | 1.51823 / 58.9 | element 6 |
| 11 | 42.37215 | 25.149 | air |  |
| 12 | infinity | 32.457 | air | stop |
| 13 | 37.62668 | 4.173 | 1.43875 / 94.66 | element 7 |
| 14 | -301.69293 | 0.298 | air |  |
| 15 | 59.48099 | 1.164 | 1.7495 / 35.33 | element 8 |
| 16 | 21.96065 | 4.969 | 1.53775 / 74.7 | element 9 |
| 17 | 21857.03559 | 2.2 | air |  |
| 18 | 341.75347 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 30.37451 | 1.921 | air |  |
| 20 | 41.51001 | 3.48 | 1.6968 / 55.53 | element 11 |
| 21 | -169.24513 | 3.01 | air |  |
| 22 | 261.87777 | 0.96 | 1.755 / 52.32 | element 12 |
| 23 | 17.41166 | 2.8 | 2.001 / 29.13 | element 13 |
| 24 | 25.26317 | 3.2 | air |  |
| 25 | -85 | 1.5 | 1.62041 / 60.29 | element 14 |
| 26 | 165 | 4.815 | air |  |
| 27 | -57.97555 | 0.998 | 1.59522 / 67.73 | element 15 |
| 28 | 65.71377 | 4.5 | 2.00069 / 25.46 | element 16 |
| 29 | -60.11371 | 2.939 | air |  |
| 30 | 38.31662 | 6.5 | 1.6968 / 55.53 | element 17 |
| 31 | -58.90163 | 4 | air |  |
| 32 | -51.02725 | 1.25 | 2.001 / 29.13 | element 18 |
| 33 | 350 | 28.7 | air |  |
| 34 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.123 | mm | 0.484 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
