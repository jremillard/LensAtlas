# Camera lens, 24 elements, 28.8 mm, f/3.59

- lens: US7184221B2/example-6
- source: US7184221B2
- example: Numerical Example 6, TABLE-US-00006 in text.md
- type: camera lens
- elements: 24
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.8
- f_number: 3.59
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera incorporating
the same". It has 24 elements with spherical surfaces only. The focal length is 28.8 mm at f/3.59,
with a half field of 36.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 119.245 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 69.427 | 8.31 | 1.496999 / 81.6 | element 2 |
| 3 | 2874.028 | 0.15 | air |  |
| 4 | 81.906 | 6.94 | 1.496999 / 81.6 | element 3 |
| 5 | 1860.891 | 1.8 | air |  |
| 6 | 197.63 | 1.9 | 1.772499 / 49.6 | element 4 |
| 7 | 22.885 | 6.75 | air |  |
| 8 | -142.776 | 1.6 | 1.834807 / 42.7 | element 5 |
| 9 | 48.995 | 0.15 | air |  |
| 10 | 36.01 | 4.52 | 1.698947 / 30.1 | element 6 |
| 11 | -364.028 | 2.34 | air |  |
| 12 | -38.722 | 1.4 | 1.834807 / 42.7 | element 7 |
| 13 | 63.605 | 3.4 | 1.84666 / 23.9 | element 8 |
| 14 | -115.913 | 43.28 | air |  |
| 15 | infinity | 1.4 | air | stop |
| 16 | 151.712 | 1.5 | 1.805181 / 25.4 | element 9 |
| 17 | 49.354 | 4.73 | 1.48749 / 70.2 | element 10 |
| 18 | -58.993 | 0.15 | air |  |
| 19 | 86.284 | 2.99 | 1.48749 / 70.2 | element 11 |
| 20 | -132.595 | 0.15 | air |  |
| 21 | 46.167 | 3.35 | 1.572501 / 57.7 | element 12 |
| 22 | -923.062 | 1.9 | air |  |
| 23 | -145.199 | 1.5 | 1.651597 / 58.5 | element 13 |
| 24 | 143.348 | 1.71 | air |  |
| 25 | -68.339 | 1.5 | 1.622992 / 58.2 | element 14 |
| 26 | 30.247 | 3.6 | 1.805181 / 25.4 | element 15 |
| 27 | 147.328 | 15.72 | air |  |
| 28 | 281.611 | 1.5 | 1.84666 / 23.9 | element 16 |
| 29 | 35.008 | 6.33 | 1.48749 / 70.2 | element 17 |
| 30 | -42.191 | 0.15 | air |  |
| 31 | 122.418 | 3.25 | 1.517417 / 52.4 | element 18 |
| 32 | -104.441 | 0.15 | air |  |
| 33 | 38.319 | 6.6 | 1.496999 / 81.5 | element 19 |
| 34 | -45.455 | 1.5 | 1.806098 / 41 | element 20 |
| 35 | -109.278 | 1.1 | air |  |
| 36 | 116.121 | 1.5 | 1.834807 / 42.7 | element 21 |
| 37 | 20.308 | 0.54 | air |  |
| 38 | 21.236 | 9.37 | 1.620041 / 36.3 | element 22 |
| 39 | -29.161 | 0.15 | air |  |
| 40 | -31.343 | 1.8 | 1.712995 / 53.9 | element 23 |
| 41 | 31.521 | 6.06 | air |  |
| 42 | 201.994 | 4 | 1.48749 / 70.2 | element 24 |
| 43 | -248.556 | 38.970635 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.8 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
