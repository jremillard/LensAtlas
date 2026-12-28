# Zoom lens, 24 elements, 13.434 to 486.399 mm, f/2.48 to 7.02

- lens: US9778445B2/example-1
- source: US9778445B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 13.434 to 486.399
- f_number: 2.48 to 7.02
- half_field_deg: 24.5 to 0.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 24 elements with spherical surfaces only. The focal length is 13.434 to
486.399 mm at f/2.48 to 7.02, with a half field of 24.5 to 0.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d23 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 13.434 | 2.48 | 24.5 | 3.757 | 84.43 | 3 | 46.277 |
| 2 | 67.129 | 4.04 | 4.9 | 51.827 | 36.36 | 20.702 | 28.575 |
| 3 | 486.399 | 7.02 | 0.7 | 85.224 | 2.963 | 47.624 | 1.653 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.6403 | 2.193 | 1.54341 / 64.11 | element 1 |
| 2 | 53.1426 | 17.928 | 1.497 / 81.54 | element 2 |
| 3 | -784.39213 | 0.243 | air |  |
| 4 | 83.21753 | 2.024 | 1.83827 / 42.96 | element 3 |
| 5 | 51.29111 | 12.031 | 1.497 / 81.54 | element 4 |
| 6 | 3247.30104 | 2.34 | air |  |
| 7 | -360.86227 | 2.601 | 1.58913 / 61.13 | element 5 |
| 8 | 276.94512 | d8 | air |  |
| 9 | -245.08935 | 1 | 1.7097 / 56.02 | element 6 |
| 10 | 54.43469 | 2.615 | air |  |
| 11 | -108.08718 | 1 | 1.71299 / 53.87 | element 7 |
| 12 | 62.57532 | 1.056 | air |  |
| 13 | 28.43116 | 3.389 | 1.95001 / 17.5 | element 8 |
| 14 | 63.39468 | 2.599 | 1.79507 / 48.49 | element 9 |
| 15 | 27.10153 | 3.759 | air |  |
| 16 | -74.55103 | 0.8 | 1.74035 / 53.96 | element 10 |
| 17 | 96.67023 | d17 | air |  |
| 18 | 289.49075 | 2.818 | 1.78003 / 50 | element 11 |
| 19 | -62.24178 | 9.153 | air |  |
| 20 | 56.50669 | 3.831 | 1.72888 / 55.06 | element 12 |
| 21 | -32.96701 | 0.823 | 1.89959 / 23.21 | element 13 |
| 22 | -104.74184 | 3 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | -44.75934 | 0.81 | 1.885 / 39.5 | element 14 |
| 25 | 14.74807 | 2.35 | 2.00001 / 26.03 | element 15 |
| 26 | 42.94455 | d26 | air |  |
| 27 | 23.75891 | 4.056 | 1.497 / 81.54 | element 16 |
| 28 | -85.9001 | 0.263 | air |  |
| 29 | 40.89615 | 1.2 | 1.79905 / 47.58 | element 17 |
| 30 | 15.85152 | 5.348 | 1.52737 / 75.11 | element 18 |
| 31 | -34.02029 | 0.166 | air |  |
| 32 | -29.26989 | 0.8 | 1.8 / 48 | element 19 |
| 33 | 27.30973 | 3.41 | 1.58644 / 66.7 | element 20 |
| 34 | -58.659 | 0.1 | air |  |
| 35 | 46.43391 | 3.77 | 1.62474 / 58.25 | element 21 |
| 36 | -28.14008 | 0.8 | 1.80001 / 48 | element 22 |
| 37 | -93.70162 | 10 | air |  |
| 38 | -75.95737 | 0.8 | 1.79998 / 48 | element 23 |
| 39 | 9.89884 | 3.996 | 1.72738 / 28.63 | element 24 |
| 40 | 2785.29076 | 5 | air |  |
| 41 | infinity | 4 | 1.51633 / 64.14 |  |
| 42 | infinity | 12.176 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 13.434 | mm | 0.0537 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 67.129 | mm | 0.269 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 486.399 | mm | 1.95 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
