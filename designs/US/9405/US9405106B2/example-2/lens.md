# Camera lens, 14 elements, 1 mm, f/1.9

- lens: US9405106B2/example-2
- source: US9405106B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 23.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
14 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
23.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67297 | 0.19546 | 1.72916 / 54.68 | element 1 |
| 2 | 7.653443 | 0.00238 | air |  |
| 3 | 1.105497 | 0.19045 | 1.80001 / 25.88 | element 2 |
| 4 | 0.585996 | 0.14025 | air |  |
| 5 | 0.871627 | 0.04761 | 1.5291 / 75.52 | element 3 |
| 6 | 0.448361 | 0.05483 | air |  |
| 7 | 0.508067 | 0.19045 | 1.79999 / 25 | element 4 |
| 8 | 0.682492 | 0.07251 | air |  |
| 9 | 3.216995 | 0.04761 | 1.47999 / 82.14 | element 5 |
| 10 | 0.463854 | 0.13442 | air |  |
| 11 | -0.637649 | 0.2099 | 1.80001 / 48 | element 6 |
| 12 | -0.551174 | 0.01695 | air |  |
| 13 | -0.485594 | 0.11359 | 1.61266 / 36.73 | element 7 |
| 14 | -0.977088 | 0.00238 | air |  |
| 15 | 1.252631 | 0.33352 | 1.497 / 81.54 | element 8 |
| 16 | -0.501355 | 0.04761 | 1.75001 / 44.35 | element 9 |
| 17 | -0.687163 | 0.17316 | air |  |
| 18 | infinity | 0.36651 | air | stop |
| 19 | -66.061965 | 0.15518 | 1.497 / 81.54 | element 10 |
| 20 | -0.55876 | 0.0357 | 1.804 / 46.58 | element 11 |
| 21 | -1.134912 | 0.29605 | air |  |
| 22 | 1.383731 | 0.10962 | 1.497 / 81.54 | element 12 |
| 23 | 406.379062 | 0.04638 | air |  |
| 24 | 2.012916 | 0.04761 | 1.85001 / 37.3 | element 13 |
| 25 | 0.876393 | 0.31139 | air |  |
| 26 | 1.114441 | 0.21602 | 1.69931 / 46.97 | element 14 |
| 27 | -5.467531 | 0.23806 | air |  |
| 28 | infinity | 0.05475 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.34727 | air | to the image |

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
