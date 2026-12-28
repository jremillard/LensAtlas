# Camera lens, 20 elements, 81.6 mm, f/4.6

- lens: US8405915B2/example-4
- source: US8405915B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 81.6
- f_number: 4.6
- half_field_deg: 14.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zooming optical system, optical apparatus and
zooming optical system manufacturing method". It has 20 elements with spherical surfaces only. The
focal length is 81.6 mm at f/4.6, with a half field of 14.95 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 26.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.95 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.2852 | 3.3 | 1.79952 / 42.3 | element 1 |
| 2 | 79.626 | 10.6 | 1.49782 / 82.5 | element 2 |
| 3 | -541.0387 | 0.1 | air |  |
| 4 | 94.046 | 3.7 | 1.49782 / 82.5 | element 3 |
| 5 | 141.4849 | 11.6537 | air |  |
| 6 | 84.8758 | 3 | 1.84666 / 23.8 | element 4 |
| 7 | 57.932 | 10 | 1.58913 / 61.2 | element 5 |
| 8 | 885.9292 | 2.0226 | air |  |
| 9 | 862.8124 | 2 | 1.795 / 45.3 | element 6 |
| 10 | 48.1688 | 4 | air |  |
| 11 | -176.6867 | 2 | 1.741 / 52.7 | element 7 |
| 12 | 34.0469 | 6.7 | 1.84666 / 23.8 | element 8 |
| 13 | -305.808 | 4.2 | air |  |
| 14 | -74.2246 | 2 | 1.816 / 46.6 | element 9 |
| 15 | 181.5933 | 51.8351 | air |  |
| 16 | 111.3175 | 3.9 | 1.62299 / 58.2 | element 10 |
| 17 | -203.7316 | 0.1 | air |  |
| 18 | 52.5848 | 7 | 1.48749 / 70.5 | element 11 |
| 19 | -64.132 | 2 | 1.7552 / 27.5 | element 12 |
| 20 | 289.7602 | 0.5 | air |  |
| 21 | 54.1239 | 4.8 | 1.48749 / 70.5 | element 13 |
| 22 | -195.6914 | 2.4769 | air |  |
| 23 | -89.0244 | 1.8 | 1.60311 / 60.7 | element 14 |
| 24 | 24.8548 | 3 | 1.70154 / 41.2 | element 15 |
| 25 | 45.6872 | 7.6 | air |  |
| 26 | infinity | 16.2448 | air | stop |
| 27 | 64.6827 | 3.5 | 1.48749 / 70.5 | element 16 |
| 28 | -104.5194 | 0.1 | air |  |
| 29 | 51.5479 | 1.5 | 1.834 / 37.2 | element 17 |
| 30 | 32.0407 | 4.7 | 1.48749 / 70.5 | element 18 |
| 31 | -120.2933 | 21.1668 | air |  |
| 32 | -35.115 | 1.5 | 1.804 / 46.6 | element 19 |
| 33 | 45.0203 | 4 | 1.72825 / 28.5 | element 20 |
| 34 | -135.5442 | 54.999732 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 81.6 | mm | 0.326 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 55 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
