# Camera lens, 15 elements, 56.1 mm, f/4.09

- lens: US7336429B2/example-1
- source: US7336429B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.1
- f_number: 4.09
- half_field_deg: 15.21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 56.1 mm at f/4.09, with a half field of 15.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.205 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 417.4993 | 2 | 1.84666 | element 1 |
| 2 | 133.3491 | 4.4536 | 1.49782 | element 2 |
| 3 | -141.7114 | 14.30036 | air |  |
| 4 | 64.452 | 4.0807 | 1.48749 | element 3 |
| 5 | 2262.3455 | 2.13584 | air |  |
| 6 | -462.4291 | 1.2 | 1.772499 | element 4 |
| 7 | 17.9498 | 3.2808 | 1.84666 | element 5 |
| 8 | 45.2562 | 2.8986 | air |  |
| 9 | -34.5394 | 1.2 | 1.772499 | element 6 |
| 10 | -1213.4241 | 23.67293 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 99.1963 | 3.9731 | 1.743997 | element 7 |
| 13 | -48.2869 | 0.2 | air |  |
| 14 | 38.2868 | 4.3528 | 1.49782 | element 8 |
| 15 | -35.8183 | 1.2 | 1.805181 | element 9 |
| 16 | 240.5647 | 0.2 | air |  |
| 17 | 20.8737 | 3.2567 | 1.48749 | element 10 |
| 18 | 31.2716 | 6.8444 | air |  |
| 19 | -65.0908 | 1.8463 | 1.48749 | element 11 |
| 20 | -40.2149 | 3.0001 | air |  |
| 21 | 196.1377 | 2.4039 | 1.805181 | element 12 |
| 22 | -31.659 | 1.1 | 1.804398 | element 13 |
| 23 | 36.1156 | 10.1524 | air |  |
| 24 | 47.4244 | 2.7602 | 1.70154 | element 14 |
| 25 | -74.0896 | 1.5079 | air |  |
| 26 | -20.8104 | 1.1 | 1.72342 | element 15 |
| 27 | -58.1366 | 39.479428 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.1 | mm | 0.224 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
