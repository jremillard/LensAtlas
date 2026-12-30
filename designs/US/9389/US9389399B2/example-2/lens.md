# Camera lens, 16 elements, 1 mm, f/1.89

- lens: US9389399B2/example-2
- source: US9389399B2
- example: Example 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.89
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 16 elements with spherical surfaces only. The focal length is 1 mm at f/1.89, with a half field
of 42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.556584 | 0.3611 | 1.7725 / 49.6 | element 1 |
| 2 | 14.140638 | 0.0278 | air |  |
| 3 | 3.052426 | 0.1 | 1.618 / 63.33 | element 2 |
| 4 | 1.301315 | 0.8444 | air |  |
| 5 | 3.095693 | 0.0833 | 1.80809 / 22.76 | element 3 |
| 6 | 1.218814 | 0.2866 | air |  |
| 7 | 13.671105 | 0.0833 | 1.497 / 81.54 | element 4 |
| 8 | 1.678148 | 0.7411 | air |  |
| 9 | 18.86077 | 0.5555 | 1.8061 / 40.92 | element 5 |
| 10 | -1.059748 | 0.0833 | 1.71736 / 29.52 | element 6 |
| 11 | -8.377437 | 0.0167 | air |  |
| 12 | 16.673103 | 0.2111 | 1.84661 / 23.78 | element 7 |
| 13 | -5.345223 | 0.4244 | air |  |
| 14 | -2.508076 | 0.0833 | 1.83481 / 42.73 | element 8 |
| 15 | 2.508076 | 0.3055 | 1.84139 / 24.56 | element 9 |
| 16 | -3.005263 | 0.1305 | air |  |
| 17 | infinity | 0.2411 | air | stop |
| 18 | 1.462289 | 0.1389 | 1.51633 / 64.14 | element 10 |
| 19 | 2.029938 | 0.2795 | air |  |
| 20 | 2.872447 | 0.0833 | 1.80518 / 25.42 | element 11 |
| 21 | 1.345336 | 0.4 | 1.497 / 81.54 | element 12 |
| 22 | -5.805069 | 0.0744 | air |  |
| 23 | 2.145907 | 0.0833 | 1.80518 / 25.42 | element 13 |
| 24 | 1.454239 | 0.0989 | air |  |
| 25 | 2.828805 | 0.5 | 1.497 / 81.54 | element 14 |
| 26 | -1.167795 | 0.0833 | 1.80518 / 25.42 | element 15 |
| 27 | -2.751227 | 0.0378 | air |  |
| 28 | 27.543948 | 0.2111 | 1.72342 / 37.95 | element 16 |
| 29 | -3.8583 | 1.3888 | air |  |
| 30 | infinity | 0.1278 | 1.5168 / 64.2 |  |
| 31 | infinity | 0.3709 | air | to the image |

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
- Corrected on 2026-12-30: the radius of surface 9 is 18.86077; the patent prints 18.36077.
  US9261678B2 prints the same lens with 18.86077. The light spots in the field are then less than
  half as large (0.76 instead of 1.74 in the middle).
