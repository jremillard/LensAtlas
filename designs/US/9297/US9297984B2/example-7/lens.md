# Telephoto lens, 12 elements, 293.998 mm, f/4.06

- lens: US9297984B2/example-7
- source: US9297984B2
- example: Example 7, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 293.998
- f_number: 4.06
- half_field_deg: 2.15
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by OLYMPUS CORPORATION from the patent "Image forming lens system and image pickup
apparatus using the same". It has 12 elements with spherical surfaces only. The focal length is
293.998 mm at f/4.06, with a half field of 2.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 2.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 210.94 | 7.5 | 1.497 / 81.54 | element 1 |
| 2 | -594.912 | 0.3 | air |  |
| 3 | 84.134 | 12 | 1.497 / 81.54 | element 2 |
| 4 | -376.138 | 0.5 | air |  |
| 5 | -435.916 | 3.5 | 1.883 / 40.76 | element 3 |
| 6 | 571.205 | 43.11 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 54.718 | 2.5 | 1.8402 / 33.38 | element 4 |
| 9 | 35.511 | 9.24 | 1.497 / 81.54 | element 5 |
| 10 | 113.892 | 7 | air |  |
| 11 | infinity | 3.5 | air |  |
| 12 | 204.348 | 5.98 | 1.8081 / 22.76 | element 6 |
| 13 | -112.102 | 2.57 | 1.883 / 40.76 | element 7 |
| 14 | 50.433 | 15 | air |  |
| 15 | 55.276 | 5.39 | 1.497 / 81.54 | element 8 |
| 16 | -447.25 | 2 | air |  |
| 17 | 80 | 2 | 1.54711 / 53 | element 9 |
| 18 | 32.225 | 4 | 1.85818 / 27.52 | element 10 |
| 19 | 36.616 | 5.209 | air |  |
| 20 | -570.008 | 1 | 1.497 / 81.55 | element 11 |
| 21 | 34.412 | 52.046 | air |  |
| 22 | 77.042 | 4.5 | 1.497 / 81.55 | element 12 |
| 23 | -77.403 | 34.738974 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 293.998 | mm | 1.18 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 34.733 | mm | 0.147 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 2.15 deg | 11.15 | mm | 0.223 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
