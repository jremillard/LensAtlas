# Camera lens, 17 elements, 57.368 mm, f/2.5

- lens: US8699139B2/example-7
- source: US8699139B2
- example: Practical Example 7, TABLE-US-00008 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 57.368
- f_number: 2.5
- half_field_deg: 19.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 57.368 mm at f/2.5, with a half field of 19.22 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.218 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 160.948 | 10.5 | 1.713 / 53.93 | element 1 |
| 2 | 596.64 | 0.3 | air |  |
| 3 | 138.371 | 5.2 | 1.497 / 81.6 | element 2 |
| 4 | 68.784 | 19.413 | air |  |
| 5 | 625.945 | 4.3 | 1.497 / 81.6 | element 3 |
| 6 | 87.138 | 13.773 | air |  |
| 7 | -390.095 | 3.8 | 1.6727 / 32.17 | element 4 |
| 8 | 142.422 | 27.156 | air |  |
| 9 | -252.725 | 4.8 | 1.5927 / 35.44 | element 5 |
| 10 | 180.608 | 31.184 | air |  |
| 11 | 530.682 | 10 | 1.7433 / 49.22 | element 6 |
| 12 | -139.353 | 27.985 | air |  |
| 13 | -85.625 | 3.8 | 1.6485 / 53.03 | element 7 |
| 14 | 210.378 | 4.542 | air |  |
| 15 | 2078.135 | 8.5 | 1.59282 / 68.62 | element 8 |
| 16 | -118.471 | 0.3 | air |  |
| 17 | 170.624 | 14 | 1.497 / 81.6 | element 9 |
| 18 | -106.929 | 95.711 | air |  |
| 19 | -423.431 | 3 | 1.497 / 81.6 | element 10 |
| 20 | 78.951 | 4.764 | air |  |
| 21 | 84.406 | 6.969 | 1.702 / 40.19 | element 11 |
| 22 | 4965.37 | 6.98 | air |  |
| 23 | infinity | 81.593 | air | stop |
| 24 | -71.918 | 3.5 | 1.883 / 40.76 | element 12 |
| 25 | 219.762 | 2.804 | air |  |
| 26 | 274.191 | 8.882 | 1.497 / 81.6 | element 13 |
| 27 | -89.248 | 0.3 | air |  |
| 28 | 180.066 | 10.42 | 1.497 / 81.6 | element 14 |
| 29 | -98.44 | 0.3 | air |  |
| 30 | 176.448 | 3.2 | 1.883 / 40.76 | element 15 |
| 31 | 75.818 | 2.897 | air |  |
| 32 | 82.717 | 9.779 | 1.497 / 81.6 | element 16 |
| 33 | -501.238 | 0.7 | air |  |
| 34 | 131.532 | 7.722 | 1.497 / 81.6 | element 17 |
| 35 | -385.78 | 18.662 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5.5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.368 | mm | 0.229 | printed | TABLE-US-00008 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.218 deg | 20 | mm | 0.4 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.432323): the file puts the object at infinity (focus 0.43);
  with the printed d0 = 45000 the table focuses at 0.51, near the printed 0.5.
