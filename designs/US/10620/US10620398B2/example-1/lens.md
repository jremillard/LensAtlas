# Telephoto lens, 18 elements, 121.605 mm, f/2.88

- lens: US10620398B2/example-1
- source: US10620398B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 121.605
- f_number: 2.88
- half_field_deg: 6.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens having a high maximum imaging
magnification and a small F number and imaging apparatus". It has 18 elements with spherical
surfaces only. The focal length is 121.605 mm at f/2.88, with a half field of 6.6 degrees.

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
| 1 | 281.39013 | 3.699 | 1.6398 / 34.47 | element 1 |
| 2 | -223.90827 | 0.499 | air |  |
| 3 | 183.55525 | 3.339 | 1.43875 / 94.66 | element 2 |
| 4 | 39238.31894 | 0.5 | air |  |
| 5 | 83.59344 | 3.977 | 1.43875 / 94.66 | element 3 |
| 6 | 329.20687 | 0.39 | air |  |
| 7 | 100.15706 | 4.104 | 1.762 / 40.1 | element 4 |
| 8 | -368.92131 | 1.4 | 2.001 / 29.13 | element 5 |
| 9 | 214.82414 | 4.801 | air |  |
| 10 | -267.61392 | 1.2 | 1.51633 / 64.14 | element 6 |
| 11 | 48.04242 | 29.079 | air |  |
| 12 | infinity | 31.171 | air | stop |
| 13 | 36.93082 | 4.117 | 1.43875 / 94.66 | element 7 |
| 14 | -369.72388 | 0.1 | air |  |
| 15 | 47.17491 | 1.01 | 1.7495 / 35.33 | element 8 |
| 16 | 21.18111 | 5.224 | 1.497 / 81.54 | element 9 |
| 17 | -6673.28679 | 2.2 | air |  |
| 18 | 426.59368 | 1 | 1.84666 / 23.78 | element 10 |
| 19 | 30.19824 | 1.872 | air |  |
| 20 | 40.62933 | 4.226 | 1.6968 / 55.53 | element 11 |
| 21 | -207.68117 | 3 | air |  |
| 22 | 301.89318 | 0.96 | 1.755 / 52.32 | element 12 |
| 23 | 17.15529 | 2.8 | 2.001 / 29.13 | element 13 |
| 24 | 25.31483 | 3.2 | air |  |
| 25 | -85 | 1.5 | 1.62041 / 60.29 | element 14 |
| 26 | 165 | 4.509 | air |  |
| 27 | -57.80896 | 1.51 | 1.59522 / 67.73 | element 15 |
| 28 | 63.61394 | 4.5 | 2.00069 / 25.46 | element 16 |
| 29 | -60.96139 | 2.645 | air |  |
| 30 | 38.05641 | 6.5 | 1.6968 / 55.53 | element 17 |
| 31 | -60.17807 | 4 | air |  |
| 32 | -50.62152 | 1.25 | 2.001 / 29.13 | element 18 |
| 33 | 422.78645 | 28.68 | air |  |
| 34 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 35 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.605 | mm | 0.486 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
