# Telephoto lens, 17 elements, 121.169 mm, f/2.5

- lens: US8699139B2/example-3
- source: US8699139B2
- example: Practical Example 3, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 121.169
- f_number: 2.5
- half_field_deg: 9.37
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Konica Minolta Advanced Layers, Inc. from the patent "Variable-focal-length
projection lens system and projection apparatus". It has 17 elements with spherical surfaces only.
The focal length is 121.169 mm at f/2.5, with a half field of 9.37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 45000 from surface 1.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 586.124 | 9.097 | 1.80611 / 40.73 | element 1 |
| 2 | 159.706 | 30.808 | air |  |
| 3 | 176.143 | 24.748 | 1.497 / 81.6 | element 2 |
| 4 | -420.711 | 6.801 | air |  |
| 5 | 182.734 | 13.079 | 1.56384 / 60.82 | element 3 |
| 6 | 1105.955 | 99.206 | air |  |
| 7 | 256.321 | 3.009 | 1.497 / 81.6 | element 4 |
| 8 | 55.92 | 17.391 | air |  |
| 9 | -318.564 | 4.091 | 1.497 / 81.6 | element 5 |
| 10 | 91.114 | 2.656 | air |  |
| 11 | 72.153 | 6.003 | 1.7859 / 43.93 | element 6 |
| 12 | 138.082 | 13.896 | air |  |
| 13 | -82.586 | 3 | 1.497 / 81.6 | element 7 |
| 14 | -592.229 | 3.354 | air |  |
| 15 | -383.018 | 3.989 | 1.80611 / 40.73 | element 8 |
| 16 | -143.091 | 4.359 | air |  |
| 17 | -80.437 | 3 | 1.6727 / 32.17 | element 9 |
| 18 | 234.192 | 22.038 | air |  |
| 19 | 1228.609 | 6 | 1.834 / 37.34 | element 10 |
| 20 | -138.589 | 2.5 | air |  |
| 21 | 210.846 | 5.813 | 1.834 / 37.34 | element 11 |
| 22 | -603.364 | 0.324 | air |  |
| 23 | infinity | 65.629 | air | stop |
| 24 | -107.928 | 5 | 1.7859 / 43.93 | element 12 |
| 25 | 139.102 | 2.256 | air |  |
| 26 | 138.783 | 10.6 | 1.497 / 81.6 | element 13 |
| 27 | -105.539 | 0.851 | air |  |
| 28 | 119.023 | 12.666 | 1.497 / 81.6 | element 14 |
| 29 | -211.197 | 1.492 | air |  |
| 30 | 359.404 | 4.5 | 1.7859 / 43.93 | element 15 |
| 31 | 74.919 | 3.837 | air |  |
| 32 | 85.099 | 13 | 1.497 / 81.6 | element 16 |
| 33 | -264.567 | 57.669 | air |  |
| 34 | 114.213 | 10 | 1.497 / 81.6 | element 17 |
| 35 | infinity | 22.003 | air |  |
| 36 | infinity | 116.5 | 1.5168 / 64.19 |  |
| 37 | infinity | 5 | air |  |
| 38 | infinity | 3 | 1.48749 / 70.44 |  |
| 39 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 121.169 | mm | 0.485 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.0606 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 9.37 deg | 20 | mm | 0.4 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, object
  distance.
- **Doubtful value** `bf` (calculated 0.20224): the file puts the object at infinity (focus 0.20);
  with the printed d0 = 45000 the table focuses at 0.53, near the printed 0.5.
