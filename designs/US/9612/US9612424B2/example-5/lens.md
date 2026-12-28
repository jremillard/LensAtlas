# Camera lens, 16 elements, 1 mm, f/1.9

- lens: US9612424B2/example-5
- source: US9612424B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 34.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
16 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field of
34.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.087415 | 0.3822 | 1.7859 / 44.2 | element 1 |
| 2 | -13.798931 | 0.0982 | 1.497 / 81.54 | element 2 |
| 3 | 0.895368 | 0.4849 | air |  |
| 4 | 2.305932 | 0.0621 | 1.618 / 63.33 | element 3 |
| 5 | 1.080545 | 0.3417 | air |  |
| 6 | -1.220676 | 0.0529 | 1.80809 / 22.76 | element 4 |
| 7 | 2.121321 | 0.2475 | 1.43875 / 94.93 | element 5 |
| 8 | -5.492339 | 0.0576 | air |  |
| 9 | 31.366299 | 0.2415 | 1.834 / 37.16 | element 6 |
| 10 | -1.623877 | 0.0076 | air |  |
| 11 | 2.332739 | 0.1894 | 1.84139 / 24.56 | element 7 |
| 12 | -14.947386 | 0.4702 | air |  |
| 13 | 1.477198 | 0.2396 | 1.618 / 63.33 | element 8 |
| 14 | -1.358832 | 0.0481 | 1.51742 / 52.43 | element 9 |
| 15 | 0.938717 | 0.2278 | air |  |
| 16 | infinity | 0.2585 | air | stop |
| 17 | -8.497068 | 0.0561 | 1.83481 / 42.73 | element 10 |
| 18 | 1.110325 | 0.2213 | 1.618 / 63.33 | element 11 |
| 19 | -1.660461 | 0.077 | air |  |
| 20 | -0.757333 | 0.0481 | 1.58267 / 46.42 | element 12 |
| 21 | -1.429189 | 0.0262 | air |  |
| 22 | -20.557595 | 0.3195 | 1.497 / 81.54 | element 13 |
| 23 | -0.76856 | 0.0513 | 1.84666 / 23.78 | element 14 |
| 24 | -1.294897 | 0.008 | air |  |
| 25 | -3.439448 | 0.2103 | 1.64 / 60.08 | element 15 |
| 26 | -1.282361 | 0.008 | air |  |
| 27 | 6.069758 | 0.1656 | 1.834 / 37.16 | element 16 |
| 28 | -6.069758 | 0.2004 | air |  |
| 29 | infinity | 0.0922 | 1.51633 / 64.14 |  |
| 30 | infinity | 1.1234 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
