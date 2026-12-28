# Telephoto lens, 17 elements, 121.655 mm, f/2.5

- lens: US8699139B2/example-2
- source: US8699139B2
- example: Practical Example 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 121.655
- f_number: 2.5
- half_field_deg: 9.33
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 121.655 mm at f/2.5, with a half field of 9.33 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.332 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 597.232 | 9.1 | 1.8061 / 40.73 | element 1 |
| 2 | 154.368 | 12.459 | air |  |
| 3 | 163.107 | 24.317 | 1.618 / 63.38 | element 2 |
| 4 | -460.893 | 6.896 | air |  |
| 5 | 180.405 | 8.731 | 1.48749 / 70.45 | element 3 |
| 6 | 365.567 | 108.811 | air |  |
| 7 | 256.891 | 4.909 | 1.497 / 81.61 | element 4 |
| 8 | 59.146 | 17.526 | air |  |
| 9 | -243.617 | 4.176 | 1.43875 / 94.97 | element 5 |
| 10 | 90.006 | 0.612 | air |  |
| 11 | 72.967 | 5.925 | 1.7859 / 43.93 | element 6 |
| 12 | 123.537 | 13.481 | air |  |
| 13 | -62.15 | 3.184 | 1.62588 / 35.74 | element 7 |
| 14 | 349.454 | 5.137 | air |  |
| 15 | 780.092 | 7.692 | 1.883 / 40.8 | element 8 |
| 16 | -85.542 | 5.952 | air |  |
| 17 | -87.039 | 2.783 | 1.56732 / 42.85 | element 9 |
| 18 | 181.618 | 3.682 | air |  |
| 19 | -1054.563 | 4.04 | 1.834 / 37.35 | element 10 |
| 20 | -209.194 | 0.2 | air |  |
| 21 | 134.75 | 5.854 | 1.834 / 37.35 | element 11 |
| 22 | -410.324 | 2.32 | air |  |
| 23 | infinity | 65.722 | air | stop |
| 24 | -82.086 | 4.664 | 1.7859 / 43.93 | element 12 |
| 25 | 218.436 | 3.473 | air |  |
| 26 | 551.873 | 10.148 | 1.43875 / 94.97 | element 13 |
| 27 | -85.171 | 0.2 | air |  |
| 28 | 133.731 | 12.285 | 1.497 / 81.61 | element 14 |
| 29 | -129.456 | 1.938 | air |  |
| 30 | 155.119 | 6.296 | 1.7859 / 43.93 | element 15 |
| 31 | 75.092 | 2.799 | air |  |
| 32 | 82.02 | 12.425 | 1.497 / 81.61 | element 16 |
| 33 | -360.58 | 13.107 | air |  |
| 34 | 127.98 | 9.156 | 1.497 / 81.61 | element 17 |
| 35 | 1173.103 | 25.001 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.2 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.45 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.655 | mm | 0.487 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.0608 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.332 deg | 20 | mm | 0.4 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.199248): the file puts the object at infinity (focus 0.20);
  with the printed d0 = 45000 the table focuses at 0.53, near the printed 0.5.
