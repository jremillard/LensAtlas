# Telephoto lens, 11 elements, 48.515 mm, f/2.02

- lens: US11009676B2/example-5
- source: US11009676B2
- example: Example 5, TABLE-US-00009 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.515
- f_number: 2.02
- half_field_deg: 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 48.515 mm at f/2.02, with a half
field of 10.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 196.68312 | 8 | 1.84666 / 23.78 | element 1 |
| 2 | 231.7474 | 10.114 | air |  |
| 3 | 36.79526 | 3.406 | 1.6516 / 58.55 | element 2 |
| 4 | 96.97495 | 0.1 | air |  |
| 5 | 21.26741 | 6.059 | 1.618 / 63.33 | element 3 |
| 6 | -74.5929 | 0.81 | 1.53172 / 48.84 | element 4 |
| 7 | 14.04541 | 6.28 | air |  |
| 8 | infinity | 7.135 | air | stop |
| 9 | -16.73696 | 0.87 | 1.56732 / 42.82 | element 5 |
| 10 | 26.82531 | 10 | 1.618 / 63.33 | element 6 |
| 11 | -26.02106 | 0.2 | air |  |
| 12 | -548.42711 | 3.021 | 1.6516 / 58.55 | element 7 |
| 13 | -55.25956 | 0.2 | air |  |
| 14 | 491.0826 | 10 | 1.6516 / 58.55 | element 8 |
| 15 | -119.7611 | 3.219 | air |  |
| 16 | -131.93625 | 5.395 | 1.59551 / 39.24 | element 9 |
| 17 | 27.2336 | 7 | 1.83481 / 42.72 | element 10 |
| 18 | -56.44266 | 5.227 | air |  |
| 19 | -34.56818 | 1 | 1.69895 / 30.13 | element 11 |
| 20 | 2777777.7778 | 5 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 6.328 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.515 | mm | 0.194 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
