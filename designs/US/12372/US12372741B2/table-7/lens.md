# Telephoto lens, 21 elements, 780 mm, f/5.8

- lens: US12372741B2/table-7
- source: US12372741B2
- example: Table 7, in text.md
- type: telephoto lens
- elements: 21
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 780
- f_number: 5.8
- half_field_deg: 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Nikon Corporation from the patent "Optical system, optical apparatus, and method
for manufacturing optical system". It has 21 elements with spherical surfaces only. The focal length
is 780 mm at f/5.8, with a half field of 1.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 1.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 278.114 | 11.437 | 1.433837 / 95.16 | element 1 |
| 2 | -9931.397 | 0.536 | air |  |
| 3 | 118.79 | 17.646 | 1.433837 / 95.16 | element 2 |
| 4 | 411.233 | 88.454 | air |  |
| 5 | 80.169 | 11.75 | 1.437001 / 95.1 | element 3 |
| 6 | -7177.582 | 2.8 | 1.90265 / 35.72 | element 4 |
| 7 | 70.344 | 1.582 | air |  |
| 8 | 75.393 | 9.074 | 1.437001 / 95.1 | element 5 |
| 9 | 609.803 | 23.491 | air |  |
| 10 | 149.143 | 7.987 | 1.66382 / 27.35 | element 6 |
| 11 | -111.061 | 1.8 | 1.83481 / 42.73 | element 7 |
| 12 | 276.625 | 15.689 | air |  |
| 13 | infinity | 16.594 | air | stop |
| 14 | -2132.794 | 1.4 | 1.48749 / 70.32 | element 8 |
| 15 | 59.025 | 34.974 | air |  |
| 16 | -100.905 | 3 | 1.552981 / 55.07 | element 9 |
| 17 | -67.183 | 1.5 | air |  |
| 18 | 913.713 | 3.8 | 1.58144 / 40.98 | element 10 |
| 19 | -64.402 | 1.2 | 1.59319 / 67.9 | element 11 |
| 20 | 77.939 | 2.7 | air |  |
| 21 | -251.245 | 1.2 | 1.59349 / 67 | element 12 |
| 22 | 144.773 | 2 | air |  |
| 23 | 48.967 | 7.712 | 1.58144 / 40.98 | element 13 |
| 24 | -36.112 | 1.6 | 1.59319 / 67.9 | element 14 |
| 25 | 2585.012 | 8.971 | air |  |
| 26 | -64.468 | 1.6 | 1.92286 / 20.88 | element 15 |
| 27 | 41.597 | 7.601 | 1.62004 / 36.4 | element 16 |
| 28 | -60.377 | 5.315 | air |  |
| 29 | 118.399 | 9.843 | 1.737999 / 32.33 | element 17 |
| 30 | -31.787 | 1.6 | 1.59349 / 67 | element 18 |
| 31 | -65.797 | 5.539 | air |  |
| 32 | -61.04 | 1.6 | 1.883 / 40.66 | element 19 |
| 33 | 62.377 | 9.44 | 1.737999 / 32.33 | element 20 |
| 34 | -36.957 | 1.6 | 1.883 / 40.66 | element 21 |
| 35 | -146.016 | 72.384536 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 780 | mm | 3.12 | printed | lens table of Table 7 in text.md |
| bf | paraxial focus from the last surface of the table |  | 72.401 | mm | 0.39 | printed | lens table of Table 7 in text.md |
| ih | image height of the chief ray, magnitude | 1.57 deg | 21.7 | mm | 0.434 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 13, 15 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
