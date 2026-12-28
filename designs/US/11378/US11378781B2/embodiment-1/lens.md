# Miniature camera lens, 6 elements, 5.851 mm, f/1.79

- lens: US11378781B2/embodiment-1
- source: US11378781B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.851
- f_number: 1.79
- half_field_deg: 37.65
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 5.851 mm at f/1.79, with a half field
of 37.65 degrees.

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
- Half field: 37.6475 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6 | air | stop in the patent, stop |
| 2 | 2.124 | 1.025 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 8.951 | 0.171 | air | 2 in the patent, asphere |
| 4 | 12.166 | 0.323 | 1.6713 / 19.24 | 3 in the patent, element 2, asphere |
| 5 | 4.589 | 0.448 | air | 4 in the patent, asphere |
| 6 | 12.957 | 0.375 | 1.5835 / 28 | 5 in the patent, element 3, asphere |
| 7 | 10.177 | 0.296 | air | 6 in the patent, asphere |
| 8 | 8.118 | 0.4 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 10.93 | 0.612 | air | 8 in the patent, asphere |
| 10 | 23.466 | 0.738 | 1.5439 / 55.95 | 9 in the patent, element 5, asphere |
| 11 | -2.48 | 0.411 | air | 10 in the patent, asphere |
| 12 | -5.595 | 0.598 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | 2.378 | 0.3 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.77 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.015342 | -2.3362E-04 | 9.0797E-04 | -2.3643E-03 | 3.0077E-03 | -1.9987E-03 | 6.5584E-04 | -9.1833E-05 |
| 3 | 4.5883 | -2.6471E-02 | 1.2687E-02 | -4.0646E-03 | 4.8577E-04 | -4.9378E-05 | 4.144E-05 | -1.4318E-05 |
| 4 | -3.826 | -4.6266E-02 | 4.036E-02 | -1.4842E-02 | 3.1862E-03 | -3.8028E-04 | 1.4634E-04 | -2.3837E-05 |
| 5 | 0.28098 | -2.2856E-02 | 2.9997E-02 | 7.1762E-03 | -2.3541E-02 | 2.0709E-02 | -8.7601E-03 | 1.6903E-03 |
| 6 | 21.445 | -5.0618E-02 | 3.4937E-02 | -6.0403E-02 | 5.8961E-02 | -3.5912E-02 | 1.1721E-02 | -1.6126E-03 |
| 7 | 8.9109 | -6.8079E-02 | 5.088E-02 | -5.6032E-02 | 3.6467E-02 | -1.4847E-02 | 3.1509E-03 | -2.5833E-04 |
| 8 | 1.1988 | -8.8173E-02 | 2.9236E-02 | -8.4161E-03 | -3.0498E-03 | 3.712E-03 | -1.2395E-03 | 1.366E-04 |
| 9 | -6.1958 | -7.232E-02 | 1.2017E-02 | 2.9259E-03 | -5.5053E-03 | 3.0474E-03 | -7.1103E-04 | 6.0276E-05 |
| 10 | 0 | -1.0825E-03 | -1.7555E-02 | 1.0194E-02 | -4.826E-03 | 1.5208E-03 | -3.0237E-04 | 3.763E-05 |
| 11 | -3.066 | 3.1185E-02 | -2.8604E-02 | 1.4092E-02 | -4.4012E-03 | 8.9663E-04 | -1.1513E-04 | 8.6503E-06 |
| 12 | 0.012494 | -6.7456E-02 | 1.8386E-02 | -1.0328E-03 | -2.0299E-04 | 3.3549E-05 | -1.0253E-06 | -1.3185E-07 |
| 13 | -9.5226 | -5.1549E-02 | 1.8725E-02 | -4.993E-03 | 9.3779E-04 | -1.2324E-04 | 1.0948E-05 | -6.2128E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -2.6802E-06 | 8.2569E-08 |
| 11 | -3.2579E-07 | 3.9621E-09 |
| 12 | 1.1994E-08 | -2.9666E-10 |
| 13 | 2.0259E-08 | -2.8797E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.851 | mm | 0.0234 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.863 | mm | 0.0389 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.167 | mm | 0.0893 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -85.535 | mm | 0.684 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.682 | mm | 0.389 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.165 | mm | 0.0333 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.039 | mm | 0.0243 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6475 deg | 4.56 | mm | 0.0912 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- The text gives 2ω as 78.295 degrees in one place and Table 13 as 75.295; 75.295 is used, which
  agrees with the image height of 4.56 mm.
