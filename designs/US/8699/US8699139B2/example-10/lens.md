# Camera lens, 17 elements, 57.358 mm, f/2.5

- lens: US8699139B2/example-10
- source: US8699139B2
- example: Practical Example 10, TABLE-US-00011 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.358
- f_number: 2.5
- half_field_deg: 19.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 57.358 mm at f/2.5, with a half field of 19.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.221 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 191.085 | 10.5 | 1.691 / 54.69 | element 1 |
| 2 | 2115.024 | 0.3 | air |  |
| 3 | 165.921 | 5.2 | 1.497 / 81.6 | element 2 |
| 4 | 75.783 | 14.271 | air |  |
| 5 | 368.96 | 4.3 | 1.497 / 81.6 | element 3 |
| 6 | 77.859 | 16.064 | air |  |
| 7 | -197.703 | 3.8 | 1.6727 / 32.17 | element 4 |
| 8 | 659.318 | 20.008 | air |  |
| 9 | -180.154 | 4.8 | 1.5927 / 35.44 | element 5 |
| 10 | 136.161 | 33.553 | air |  |
| 11 | 511.352 | 10 | 1.7433 / 49.22 | element 6 |
| 12 | -134.803 | 33.968 | air |  |
| 13 | -83.38 | 3.8 | 1.6485 / 53.03 | element 7 |
| 14 | 218.058 | 4.626 | air |  |
| 15 | 4477.803 | 8.5 | 1.59282 / 68.62 | element 8 |
| 16 | -114.444 | 0.3 | air |  |
| 17 | 172.742 | 14 | 1.497 / 81.6 | element 9 |
| 18 | -105.505 | 95.621 | air |  |
| 19 | -499.023 | 3 | 1.497 / 81.6 | element 10 |
| 20 | 76.826 | 4.808 | air |  |
| 21 | 81.545 | 8.042 | 1.702 / 40.19 | element 11 |
| 22 | 1626.794 | 5.868 | air |  |
| 23 | infinity | 79.443 | air | stop |
| 24 | -67.603 | 3.5 | 1.883 / 40.76 | element 12 |
| 25 | 271.928 | 3.078 | air |  |
| 26 | 365.371 | 9.022 | 1.497 / 81.6 | element 13 |
| 27 | -82.183 | 0.3 | air |  |
| 28 | 182.702 | 10.624 | 1.497 / 81.6 | element 14 |
| 29 | -98.167 | 0.3 | air |  |
| 30 | 177.255 | 3.2 | 1.883 / 40.76 | element 15 |
| 31 | 75.829 | 3.101 | air |  |
| 32 | 83.45 | 9.748 | 1.497 / 81.6 | element 16 |
| 33 | -579.13 | 0.7 | air |  |
| 34 | 130.467 | 7.855 | 1.497 / 81.6 | element 17 |
| 35 | -370.385 | 18.59 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5.5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.358 | mm | 0.229 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.221 deg | 20 | mm | 0.4 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.436395): the file puts the object at infinity (focus 0.44);
  with the printed d0 = 45000 the table focuses at 0.51, near the printed 0.5.
