# Camera lens, 18 elements, 82.58 mm, f/4.55

- lens: US10254520B2/example-1
- source: US10254520B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.58
- f_number: 4.55
- half_field_deg: 14.57
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Variable power optical system, optical device,
and manufacturing method for variable power optical system". It has 18 elements with spherical
surfaces only. The focal length is 82.58 mm at f/4.55, with a half field of 14.57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 18.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.57 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.463 | 2.5 | 1.84666 / 23.8 | element 1 |
| 2 | 53.64 | 0.17 | air |  |
| 3 | 54.383 | 7.488 | 1.49782 / 82.57 | element 2 |
| 4 | 351.083 | 0.1 | air |  |
| 5 | 103.602 | 4.963 | 1.48749 / 70.31 | element 3 |
| 6 | -1689.645 | 1 | air |  |
| 7 | 77.466 | 1 | 1.6968 / 55.52 | element 4 |
| 8 | 31.428 | 8.906 | air |  |
| 9 | -60.298 | 1 | 1.456 / 91.36 | element 5 |
| 10 | 86.778 | 20.9 | air |  |
| 11 | 45.641 | 4.728 | 1.84666 / 23.8 | element 6 |
| 12 | -174.683 | 8.745 | air |  |
| 13 | -70.155 | 5.44 | 1.456 / 91.36 | element 7 |
| 14 | -54.126 | 1 | 1.78472 / 25.64 | element 8 |
| 15 | 243.505 | 2.485 | air |  |
| 16 | -38.089 | 1 | 1.902 / 25.26 | element 9 |
| 17 | -88.608 | 12.633 | air |  |
| 18 | infinity | 1 | air | stop |
| 19 | 64.422 | 5.197 | 1.49782 / 82.57 | element 10 |
| 20 | -60.192 | 0.1 | air |  |
| 21 | 92.117 | 1.646 | 1.95 / 29.37 | element 11 |
| 22 | 26.483 | 7.056 | 1.62004 / 36.4 | element 12 |
| 23 | -125.542 | 25.494 | air |  |
| 24 | -34.179 | 1.544 | 1.68893 / 31.16 | element 13 |
| 25 | -104.367 | 0.155 | air |  |
| 26 | 60.179 | 4.668 | 1.49782 / 82.57 | element 14 |
| 27 | -70.045 | 8.001 | air |  |
| 28 | 407.807 | 2.142 | 2.00069 / 25.46 | element 15 |
| 29 | -276.079 | 23.789 | air |  |
| 30 | 62.597 | 2 | 1.85026 / 32.35 | element 16 |
| 31 | 17.984 | 7.208 | 1.78472 / 25.64 | element 17 |
| 32 | 170.439 | 3.275 | air |  |
| 33 | -35.863 | 1.5 | 1.90366 / 31.27 | element 18 |
| 34 | -148.251 | 38.461149 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.58 | mm | 0.33 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 38.44 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.57 deg | 21.6 | mm | 0.432 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
