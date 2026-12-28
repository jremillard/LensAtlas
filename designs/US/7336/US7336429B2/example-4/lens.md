# Camera lens, 15 elements, 55 mm, f/4.12

- lens: US7336429B2/example-4
- source: US7336429B2
- example: Example 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 55
- f_number: 4.12
- half_field_deg: 15.54
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements with
spherical surfaces only. The focal length is 55 mm at f/4.12, with a half field of 15.54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 15.54 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 308.4134 | 2 | 1.84666 | element 1 |
| 2 | 106.2789 | 4.6315 | 1.49782 | element 2 |
| 3 | -126.8152 | 10.30017 | air |  |
| 4 | 53.1668 | 4.2221 | 1.48749 | element 3 |
| 5 | 1871.9288 | 2.12646 | air |  |
| 6 | -546.3334 | 1.2 | 1.772499 | element 4 |
| 7 | 16.4234 | 3.4716 | 1.84666 | element 5 |
| 8 | 39.8409 | 3.1014 | air |  |
| 9 | -32.6699 | 1.2 | 1.772499 | element 6 |
| 10 | 2314.4234 | 23.79408 | air |  |
| 11 | infinity | 1.4 | air | stop |
| 12 | 84.7022 | 3.2501 | 1.743997 | element 7 |
| 13 | -48.5064 | 0.2 | air |  |
| 14 | 36.9013 | 4.5791 | 1.49782 | element 8 |
| 15 | -34.5264 | 1.2 | 1.805181 | element 9 |
| 16 | 241.1237 | 0.2 | air |  |
| 17 | 21.7937 | 2.3239 | 1.48749 | element 10 |
| 18 | 31.364 | 7.4049 | air |  |
| 19 | -70.1682 | 1.8928 | 1.48749 | element 11 |
| 20 | -39.7784 | 3.0027 | air |  |
| 21 | 225.188 | 2.3992 | 1.805181 | element 12 |
| 22 | -31.0187 | 1.1 | 1.804398 | element 13 |
| 23 | 36.9108 | 10.1647 | air |  |
| 24 | 49.6909 | 3.1938 | 1.70154 | element 14 |
| 25 | -79.7645 | 1.5415 | air |  |
| 26 | -20.948 | 1.1 | 1.72342 | element 15 |
| 27 | -52.3428 | 38.999405 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 55 | mm | 0.22 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
