# Telephoto lens, 11 elements, 1 mm, f/2.3

- lens: US9201213B2/example-6
- source: US9201213B2
- example: Example 6, TABLE-US-00006 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.3, with a half field
of 10.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.0642017 | 0.02062 | 1.58144 / 40.75 | element 1 |
| 2 | 0.5085165 | 0.11492 | air |  |
| 3 | 0.6317055 | 0.08251 | 1.8 / 29.84 | element 2 |
| 4 | 6.8173768 | 0.00206 | air |  |
| 5 | 0.3987793 | 0.14564 | 1.497 / 81.54 | element 3 |
| 6 | 16.8650236 | 0.0553 | air |  |
| 7 | 3.4764624 | 0.01547 | 1.6668 / 33.05 | element 4 |
| 8 | 0.2909902 | 0.11119 | air |  |
| 9 | -0.6126875 | 0.02062 | 1.51742 / 52.43 | element 5 |
| 10 | 0.2954432 | 0.13256 | 1.43875 / 94.93 | element 6 |
| 11 | -0.6557125 | 0.02062 | air |  |
| 12 | infinity | 0.14892 | air | stop |
| 13 | 0.4392788 | 0.05154 | 1.497 / 81.54 | element 7 |
| 14 | -2.9032951 | 0.03284 | air |  |
| 15 | 1.0384115 | 0.10308 | 1.58913 / 61.14 | element 8 |
| 16 | -0.3716181 | 0.01546 | 1.71736 / 29.52 | element 9 |
| 17 | 0.3932337 | 0.10308 | air |  |
| 18 | 0.6966758 | 0.10818 | 1.80518 / 25.42 | element 10 |
| 19 | -0.5527062 | 0.10308 | air |  |
| 20 | -0.4087779 | 0.01546 | 1.51742 / 52.43 | element 11 |
| 21 | 2.0186147 | 0.05154 | air |  |
| 22 | infinity | 0.02371 | 1.51632 / 64 |  |
| 23 | infinity | 0.2277 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
