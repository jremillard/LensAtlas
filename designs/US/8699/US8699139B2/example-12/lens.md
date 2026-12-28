# Camera lens, 17 elements, 57.444 mm, f/2.5

- lens: US8699139B2/example-12
- source: US8699139B2
- example: Practical Example 12, TABLE-US-00013 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.444
- f_number: 2.5
- half_field_deg: 19.19
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 57.444 mm at f/2.5, with a half field of 19.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.194 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 187.363 | 10.5 | 1.691 / 54.69 | element 1 |
| 2 | 1279.766 | 0.3 | air |  |
| 3 | 126.854 | 5.2 | 1.497 / 81.6 | element 2 |
| 4 | 70.611 | 17.099 | air |  |
| 5 | 1107.913 | 4.3 | 1.497 / 81.6 | element 3 |
| 6 | 83.366 | 14.23 | air |  |
| 7 | -298.63 | 3.8 | 1.6727 / 32.17 | element 4 |
| 8 | 198.143 | 20.127 | air |  |
| 9 | -258.316 | 4.8 | 1.5927 / 35.44 | element 5 |
| 10 | 149.477 | 32.875 | air |  |
| 11 | 489.465 | 10 | 1.7433 / 49.22 | element 6 |
| 12 | -140.748 | 38.524 | air |  |
| 13 | -82.749 | 3.8 | 1.6485 / 53.03 | element 7 |
| 14 | 217.607 | 4.495 | air |  |
| 15 | 2449.065 | 8.5 | 1.59282 / 68.62 | element 8 |
| 16 | -114.83 | 0.3 | air |  |
| 17 | 174.93 | 14 | 1.497 / 81.6 | element 9 |
| 18 | -105.016 | 95.627 | air |  |
| 19 | -490.329 | 3 | 1.497 / 81.6 | element 10 |
| 20 | 77.468 | 3.879 | air |  |
| 21 | 81.645 | 10.269 | 1.702 / 40.19 | element 11 |
| 22 | 1660.162 | 7.692 | air |  |
| 23 | infinity | 77.19 | air | stop |
| 24 | -69.095 | 3.5 | 1.883 / 40.76 | element 12 |
| 25 | 247.45 | 3.101 | air |  |
| 26 | 319.118 | 8.962 | 1.497 / 81.6 | element 13 |
| 27 | -85.363 | 0.3 | air |  |
| 28 | 180.166 | 10.499 | 1.497 / 81.6 | element 14 |
| 29 | -99.06 | 0.3 | air |  |
| 30 | 165.607 | 3.2 | 1.883 / 40.76 | element 15 |
| 31 | 73.996 | 3.126 | air |  |
| 32 | 81.117 | 9.59 | 1.497 / 81.6 | element 16 |
| 33 | -868.939 | 0.7 | air |  |
| 34 | 128.202 | 8.021 | 1.497 / 81.6 | element 17 |
| 35 | -348.482 | 18.735 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5.5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.444 | mm | 0.23 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.194 deg | 20 | mm | 0.4 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.434768): the file puts the object at infinity (focus 0.43);
  with the printed d0 = 45000 the table focuses at 0.51, near the printed 0.5.
