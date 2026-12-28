# Telephoto lens, 11 elements, 1 mm, f/2.3

- lens: US9201213B2/example-2
- source: US9201213B2
- example: Example 2, TABLE-US-00002 in text.md
- type: telephoto lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.3
- half_field_deg: 11.4
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 11 elements with spherical surfaces only. The focal length is 1 mm at f/2.3, with a half field
of 11.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.7443773 | 0.02199 | 1.60342 / 38.03 | element 1 |
| 2 | 0.7174787 | 0.12665 | air |  |
| 3 | 0.688239 | 0.077 | 1.801 / 34.97 | element 2 |
| 4 | 3.5629482 | 0.05498 | air |  |
| 5 | 0.407025 | 0.16518 | 1.497 / 81.54 | element 3 |
| 6 | -4.358997 | 0.0224 | air |  |
| 7 | -3.1771794 | 0.02199 | 1.54814 / 45.79 | element 4 |
| 8 | 0.2862833 | 0.15395 | air |  |
| 9 | -0.429282 | 0.02199 | 1.51633 / 64.14 | element 5 |
| 10 | 0.3385717 | 0.12646 | 1.497 / 81.54 | element 6 |
| 11 | -0.4963717 | 0.03299 | air |  |
| 12 | infinity | 0.18347 | air | stop |
| 13 | 0.5232582 | 0.05498 | 1.497 / 81.54 | element 7 |
| 14 | 10.901902 | 0.03503 | air |  |
| 15 | 0.5879067 | 0.06598 | 1.58913 / 61.14 | element 8 |
| 16 | -0.659725 | 0.01649 | 1.68893 / 31.07 | element 9 |
| 17 | 0.438805 | 0.16903 | air |  |
| 18 | 0.7018087 | 0.11291 | 1.8 / 29.84 | element 10 |
| 19 | -0.678683 | 0.06115 | air |  |
| 20 | -0.4944473 | 0.03299 | 1.58144 / 40.75 | element 11 |
| 21 | 1.2213061 | 0.05498 | air |  |
| 22 | infinity | 0.02529 | 1.51632 / 64 |  |
| 23 | infinity | 0.26283 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
