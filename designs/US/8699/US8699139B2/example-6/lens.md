# Telephoto lens, 17 elements, 123.368 mm, f/2.5

- lens: US8699139B2/example-6
- source: US8699139B2
- example: Practical Example 6, TABLE-US-00007 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 123.368
- f_number: 2.5
- half_field_deg: 9.21
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 123.368 mm at f/2.5, with a half field of 9.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.205 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 405.041 | 9.097 | 1.80611 / 40.73 | element 1 |
| 2 | 156.417 | 3.728 | air |  |
| 3 | 155.618 | 24.748 | 1.618 / 63.39 | element 2 |
| 4 | -857.374 | 6.801 | air |  |
| 5 | 186.181 | 12 | 1.48749 / 70.44 | element 3 |
| 6 | 309.654 | 113.675 | air |  |
| 7 | 256.321 | 3 | 1.497 / 81.6 | element 4 |
| 8 | 59.703 | 17.391 | air |  |
| 9 | -234.063 | 4.091 | 1.43875 / 94.93 | element 5 |
| 10 | 91.678 | 2.551 | air |  |
| 11 | 76.247 | 6.003 | 1.7859 / 43.93 | element 6 |
| 12 | 128.8 | 12.667 | air |  |
| 13 | -70.916 | 3 | 1.62588 / 35.74 | element 7 |
| 14 | 748.04 | 7.638 | air |  |
| 15 | 7853.503 | 6.743 | 1.883 / 40.8 | element 8 |
| 16 | -97.25 | 5.274 | air |  |
| 17 | -80.11 | 3 | 1.56732 / 42.84 | element 9 |
| 18 | 374.88 | 7.129 | air |  |
| 19 | -171.097 | 5.037 | 1.834 / 37.34 | element 10 |
| 20 | -120.06 | 2.5 | air |  |
| 21 | 180.013 | 5.813 | 1.834 / 37.34 | element 11 |
| 22 | -279.425 | 2.446 | air |  |
| 23 | infinity | 65.629 | air | stop |
| 24 | -103.526 | 3 | 1.7859 / 43.93 | element 12 |
| 25 | 145.622 | 3.452 | air |  |
| 26 | 294.044 | 9.82 | 1.43875 / 94.93 | element 13 |
| 27 | -92.393 | 0.1 | air |  |
| 28 | 103.897 | 12.666 | 1.497 / 81.6 | element 14 |
| 29 | -188.849 | 15.062 | air |  |
| 30 | 137.442 | 4.5 | 1.7859 / 43.93 | element 15 |
| 31 | 73.471 | 3.541 | air |  |
| 32 | 85.544 | 10 | 1.497 / 81.6 | element 16 |
| 33 | -414.097 | 20.158 | air |  |
| 34 | 278.849 | 10 | 1.497 / 81.6 | element 17 |
| 35 | -284.343 | 26.089 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 123.368 | mm | 0.493 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.0617 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.205 deg | 20 | mm | 0.4 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.216915): the file puts the object at infinity (focus 0.22);
  with the printed d0 = 45000 the table focuses at 0.55, near the printed 0.5.
