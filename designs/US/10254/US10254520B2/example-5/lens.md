# Camera lens, 16 elements, 80 mm, f/4.1

- lens: US10254520B2/example-5
- source: US10254520B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 80
- f_number: 4.1
- half_field_deg: 14.93
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable power optical system, optical device,
and manufacturing method for variable power optical system". It has 16 elements with spherical
surfaces only. The focal length is 80 mm at f/4.1, with a half field of 14.93 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.937 | 6.708 | 1.59319 / 67.9 | element 1 |
| 2 | -137.27 | 1 | 1.95 / 29.37 | element 2 |
| 3 | -264.285 | 1 | air |  |
| 4 | 239.979 | 1 | 1.603 / 65.44 | element 3 |
| 5 | 50.245 | 4.246 | air |  |
| 6 | -107.498 | 2.354 | 1.84666 / 23.8 | element 4 |
| 7 | -65.315 | 3.811 | air |  |
| 8 | -76.469 | 1 | 1.49782 / 82.57 | element 5 |
| 9 | 117.781 | 28.09 | air |  |
| 10 | 42.193 | 2.805 | 1.7552 / 27.57 | element 6 |
| 11 | 82.774 | 4.486 | air |  |
| 12 | -33.017 | 4.297 | 1.902 / 25.26 | element 7 |
| 13 | -20.221 | 1 | 1.79504 / 28.69 | element 8 |
| 14 | -89.946 | 13.553 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 174.374 | 3.8 | 1.7859 / 44.17 | element 9 |
| 17 | -83.187 | 0.1 | air |  |
| 18 | 122.688 | 1 | 1.834 / 37.18 | element 10 |
| 19 | 31.155 | 6.647 | 1.49782 / 82.57 | element 11 |
| 20 | -109.319 | 34.099 | air |  |
| 21 | -35.609 | 1.199 | 1.74077 / 27.74 | element 12 |
| 22 | -49.798 | 0.1 | air |  |
| 23 | 52.926 | 7 | 1.59319 / 67.9 | element 13 |
| 24 | -96.479 | 4.338 | air |  |
| 25 | 210.716 | 1.5 | 1.72 / 43.61 | element 14 |
| 26 | 47.5 | 18.107 | air |  |
| 27 | -105.559 | 2.401 | 1.84666 / 23.8 | element 15 |
| 28 | -60.905 | 22.75 | air |  |
| 29 | -27.59 | 1.499 | 1.456 / 91.36 | element 16 |
| 30 | -43.138 | 39.010736 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 80 | mm | 0.32 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39 | mm | 0.156 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.93 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
