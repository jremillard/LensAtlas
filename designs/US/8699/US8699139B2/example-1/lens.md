# Camera lens, 16 elements, 85.352 mm, f/2.5

- lens: US8699139B2/example-1
- source: US8699139B2
- example: Practical Example 1, TABLE-US-00002 in text.md
- type: camera lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 85.352
- f_number: 2.5
- half_field_deg: 13.18
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 16 elements with spherical surfaces only.
The focal length is 85.352 mm at f/2.5, with a half field of 13.18 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.183 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 348.18 | 6.796 | 1.8061 / 40.73 | element 1 |
| 2 | 133.294 | 35.757 | air |  |
| 3 | 152.166 | 25.303 | 1.48749 / 70.45 | element 2 |
| 4 | -313.986 | 0.2 | air |  |
| 5 | 149.844 | 8.497 | 1.58913 / 61.24 | element 3 |
| 6 | 295.633 | 79.069 | air |  |
| 7 | 213.514 | 3.545 | 1.497 / 81.61 | element 4 |
| 8 | 56.325 | 15.041 | air |  |
| 9 | -314.856 | 2.997 | 1.497 / 81.61 | element 5 |
| 10 | 48.801 | 2.691 | air |  |
| 11 | 51.451 | 6.514 | 1.8042 / 46.49 | element 6 |
| 12 | 105.477 | 8.867 | air |  |
| 13 | -78.716 | 1.928 | 1.6727 / 32.17 | element 7 |
| 14 | 147.007 | 23.121 | air |  |
| 15 | 520.229 | 5.016 | 1.883 / 40.8 | element 8 |
| 16 | -134.425 | 0.2 | air |  |
| 17 | 385.532 | 3.198 | 1.883 / 40.8 | element 9 |
| 18 | -471.963 | 6.04 | air |  |
| 19 | 92.46 | 2.654 | 1.6727 / 32.17 | element 10 |
| 20 | 105.093 | 5.422 | air |  |
| 21 | infinity | 59.776 | air | stop |
| 22 | -61.37 | 4.278 | 1.8042 / 46.49 | element 11 |
| 23 | 200.163 | 2.795 | air |  |
| 24 | 334.73 | 8.908 | 1.497 / 81.61 | element 12 |
| 25 | -76.012 | 0.2 | air |  |
| 26 | 166.588 | 10.823 | 1.497 / 81.61 | element 13 |
| 27 | -82.86 | 0.215 | air |  |
| 28 | 222.187 | 5.336 | 1.883 / 40.8 | element 14 |
| 29 | 78.922 | 2.936 | air |  |
| 30 | 89.154 | 9.819 | 1.497 / 81.61 | element 15 |
| 31 | -304.102 | 0.745 | air |  |
| 32 | 105.484 | 9.164 | 1.497 / 81.61 | element 16 |
| 33 | -517.689 | 19.676 | air |  |
| 34 | infinity | 116.5 | 1.5168 / 64.2 |  |
| 35 | infinity | 5 | air |  |
| 36 | infinity | 3 | 1.48749 / 70.45 |  |
| 37 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 85.352 | mm | 0.341 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 13.183 deg | 20 | mm | 0.4 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.383779): the file puts the object at infinity (focus 0.38);
  with the printed d0 = 45000 the table focuses at 0.54, near the printed 0.5.
