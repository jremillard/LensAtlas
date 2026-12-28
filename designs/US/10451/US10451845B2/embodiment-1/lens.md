# Miniature camera lens, 7 elements, 4.643 mm, f/1.89

- lens: US10451845B2/embodiment-1
- source: US10451845B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.643
- f_number: 1.89
- half_field_deg: 36.74
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 4.643 mm at f/1.89, with a half field of
36.74 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.74 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.46 | air | stop in the patent, stop |
| 2 | 1.694 | 0.514 | 1.544 / 56 | 1 in the patent, element 1, asphere |
| 3 | 2.97 | 0.03 | air | 2 in the patent, asphere |
| 4 | 2.925 | 0.412 | 1.544 / 56 | 3 in the patent, element 2, asphere |
| 5 | 4.746 | 0.023 | air | 4 in the patent, asphere |
| 6 | 4.317 | 0.257 | 2.002 / 20.7 | 5 in the patent, element 3, asphere |
| 7 | 3.085 | 0.262 | air | 6 in the patent, asphere |
| 8 | 7.692 | 0.329 | 1.756 / 45.7 | 7 in the patent, element 4, asphere |
| 9 | 23.343 | 0.42 | air | 8 in the patent, asphere |
| 10 | -8.837 | 0.369 | 1.635 / 24 | 9 in the patent, element 5, asphere |
| 11 | -15.572 | 0.314 | air | 10 in the patent, asphere |
| 12 | 8.105 | 0.79 | 1.544 / 56 | 11 in the patent, element 6, asphere |
| 13 | -2.856 | 0.281 | air | 12 in the patent, asphere |
| 14 | -9.485226308 | 0.31 | 1.535 / 56 | 13 in the patent, element 7, asphere |
| 15 | 1.546786555 | 0.5 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.516 / 64.16 | 15 in the patent |
| 17 | infinity | 0.26 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.40264 | 3.895E-03 | 2.4517E-03 | -7.8896E-03 | 5.0691E-03 | -1.1978E-03 | -1.2572E-03 | 4.6072E-04 |
| 3 | -1.3019 | -2.1404E-03 | 3.0081E-03 | -3.2374E-03 | 1.7363E-03 | 0 | 0 | 0 |
| 4 | 2.58 | -4.7271E-03 | 8.4358E-03 | -2.2214E-03 | -5.9891E-04 | 0 | 0 | 0 |
| 5 | 12.042 | -1.6585E-01 | 3.4204E-01 | -6.1428E-01 | 6.7287E-01 | -4.4544E-01 | 1.6527E-01 | -2.7102E-02 |
| 6 | 11.859 | -1.2546E-01 | 2.2471E-01 | -3.8376E-01 | 4.2484E-01 | -2.793E-01 | 1.0734E-01 | -2.0943E-02 |
| 7 | 6.9348 | -3.7246E-02 | 5.5361E-02 | -1.0481E-01 | 1.6786E-01 | -1.8113E-01 | 1.3112E-01 | -4.5193E-02 |
| 8 | 22.925 | -2.6421E-02 | -1.8252E-02 | 3.1888E-02 | -1.3849E-01 | 2.1748E-01 | -1.7151E-01 | 5.5815E-02 |
| 9 | 64.51 | -2.5643E-02 | -2.4087E-02 | 4.4791E-02 | -1.2131E-01 | 1.3416E-01 | -7.8431E-02 | 1.9318E-02 |
| 10 | -96.302 | -9.488E-02 | -4.7281E-02 | 1.702E-01 | -2.591E-01 | 2.0982E-01 | -9.2544E-02 | 1.6745E-02 |
| 11 | -90 | -8.4183E-02 | -7.4106E-02 | 1.5619E-01 | -1.4205E-01 | 7.5665E-02 | -2.1254E-02 | 2.3885E-03 |
| 12 | 5.1582 | 2.8141E-02 | -1.2834E-01 | 1.0707E-01 | -6.1214E-02 | 2.2667E-02 | -4.9387E-03 | 4.7145E-04 |
| 13 | -25.957 | 9.8832E-02 | -9.8528E-02 | 4.7774E-02 | -1.4632E-02 | 2.7526E-03 | -2.9259E-04 | 1.3493E-05 |
| 14 | 3.4256 | -1.3766E-01 | 6.0705E-02 | -1.2129E-02 | 1.3639E-03 | -8.684E-05 | 2.8091E-06 | -3.0495E-08 |
| 15 | -11.091 | -9.7497E-02 | 4.0595E-02 | -1.118E-02 | 1.8467E-03 | -1.707E-04 | 7.9417E-06 | -1.3688E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.643 | mm | 0.0186 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.351 | mm | 0.0508 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.985 | mm | 0.104 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.041 | mm | 0.0963 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.04 | mm | 0.12 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.879 | mm | 0.263 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.983 | mm | 0.0319 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.463 | mm | 0.0197 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 36.74 deg | 3.512 | mm | 0.0702 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
