# Zoom lens, 9 elements, 2.83 to 13.294 mm, f/3.24 to 6.92

- lens: US9274326B2/embodiment-7
- source: US9274326B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.83 to 13.294
- f_number: 3.24 to 6.92
- half_field_deg: 90 to 16
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 9 elements and 9 aspheric surfaces. The focal length is
2.83 to 13.294 mm at f/3.24 to 6.92, with a half field of 90 to 16 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 2.8298 | 3.24216 | 90 | 12.8191 | 2.7187 | 2.1447 | 0.497997 |
| 2 | 4.9875 | 3.95272 | 44 | 5.8542 | 2.31 | 5.0249 | 0.518779 |
| 3 | 13.2939 | 6.92235 | 16 | 0.3294 | 2.7119 | 14.6412 | 0.536174 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.607 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 6.9093 | 4.4379 | air |  |
| 3 | 37.0951 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 5.6839 | 0.8589 | air | asphere |
| 5 | 6.0507 | 1.7134 | 2.00272 / 19.3 | element 3, asphere |
| 6 | 8.9292 | d6 | air | asphere |
| 7 | 4.7284 | 1.0775 | 1.883 / 40.8 | element 4 |
| 8 | 20.658 | 0.45 | air |  |
| 9 | infinity | 0.45 | air | stop |
| 10 | 6.2039 | 1.1717 | 1.684 / 31.3 | element 5, asphere |
| 11 | -7.8017 | 0.3 | 2.00069 / 25.5 | element 6 |
| 12 | 3.4276 | 0.102 | air |  |
| 13 | 3.7431 | 1.3158 | 1.497 / 81.6 | element 7 |
| 14 | -11.7563 | d14 | air |  |
| 15 | -53.0899 | 0.9862 | 2.00272 / 19.3 | element 8, asphere |
| 16 | -17.9445 | d16 | air | asphere |
| 17 | -12.8538 | 0.3 | 2.00272 / 19.3 | element 9, asphere |
| 18 | -40.4612 | 0.5 | air | asphere |
| 19 | infinity | 0.58 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | -1.49894E-04 | 1.23235E-05 | -5.78567E-07 | 4.07779E-09 | 0 |
| 4 | 0 | -1.42362E-03 | 1.49001E-04 | -5.61791E-06 | 1.73032E-08 | 0 |
| 5 | 0 | -1.5837E-03 | 1.21149E-04 | -4.98031E-06 | 4.13875E-08 | 0 |
| 6 | 0 | -1.06591E-03 | 8.30821E-05 | -4.54885E-06 | 7.3488E-08 | 0 |
| 10 | 0 | -1.31726E-03 | -7.10412E-05 | 1.62552E-05 | -5.90765E-06 | 0 |
| 15 | 0 | -3.32712E-03 | -7.90057E-05 | -2.39575E-05 | 1.51085E-06 | 7.27418E-08 |
| 16 | 0 | -2.89379E-03 | -4.33422E-05 | -1.45232E-05 | 8.65554E-07 | 4.64075E-08 |
| 17 | 0 | -3.67181E-03 | 9.35482E-06 | 7.72944E-06 | -6.92056E-07 | 0 |
| 18 | 0 | -3.04844E-03 | 9.39632E-05 | -3.14207E-06 | -1.52038E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.8298 | mm | 0.0113 | printed | TABLE-US-00019 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49814 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 4.9875 | mm | 0.0199 | printed | TABLE-US-00019 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.51903 | mm | 0.006 | printed | TABLE-US-00019 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 44 deg, position 2 | 3.6773 | mm | 0.0735 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 13.2939 | mm | 0.0532 | printed | TABLE-US-00019 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53694 | mm | 0.00665 | printed | TABLE-US-00019 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 16 deg, position 3 | 3.7154 | mm | 0.0743 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 3.6645 mm at position 1: a field angle of 90 degrees or more can not be set up as an
  angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `ih_2` (calculated 3.89498), `ih_3` (calculated 3.88749): the printed height
  may be that of the image sensor, or a rounded field angle.
