# Camera lens, 14 elements, 1 mm, f/1.9

- lens: US9261678B2/example-5
- source: US9261678B2
- example: Example 5, TABLE-US-00009 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.9
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus". It
has 14 elements with spherical surfaces only. The focal length is 1 mm at f/1.9, with a half field
of 42.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.26679 | 0.4222 | 1.7725 / 49.6 | element 1 |
| 2 | 10.230017 | 0.0167 | air |  |
| 3 | 2.427674 | 0.0833 | 1.618 / 63.33 | element 2 |
| 4 | 1.219412 | 0.4488 | air |  |
| 5 | 2.804126 | 0.0833 | 1.80809 / 22.76 | element 3 |
| 6 | 1.113167 | 0.5405 | air |  |
| 7 | 5.301905 | 0.0833 | 1.497 / 81.54 | element 4 |
| 8 | 1.448442 | 0.7905 | air |  |
| 9 | 21.620563 | 0.5555 | 1.8061 / 40.92 | element 5 |
| 10 | -0.986576 | 0.1444 | 1.72825 / 28.46 | element 6 |
| 11 | -9.626014 | 0.3005 | air |  |
| 12 | -239.036909 | 0.0944 | 1.8061 / 40.92 | element 7 |
| 13 | 1.595095 | 0.4 | 1.84666 / 23.78 | element 8 |
| 14 | -4.443908 | 0.3055 | air |  |
| 15 | infinity | 0.2255 | air | stop |
| 16 | 1.303008 | 0.3055 | 1.48749 / 70.23 | element 9 |
| 17 | 1.523723 | 0.4449 | air |  |
| 18 | 3.472078 | 0.0833 | 1.80518 / 25.42 | element 10 |
| 19 | 1.147274 | 0.4055 | 1.497 / 81.54 | element 11 |
| 20 | -3.773128 | 0.0167 | air |  |
| 21 | -7.35023 | 0.3833 | 1.497 / 81.54 | element 12 |
| 22 | -1.09914 | 0.0833 | 1.80518 / 25.42 | element 13 |
| 23 | -2.543342 | 0.0167 | air |  |
| 24 | 3.670545 | 0.3833 | 1.56883 / 56.36 | element 14 |
| 25 | -3.818854 | 1.3887 | air |  |
| 26 | infinity | 0.1278 | 1.5168 / 64.2 |  |
| 27 | infinity | 0.3202 | air | to the image |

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
