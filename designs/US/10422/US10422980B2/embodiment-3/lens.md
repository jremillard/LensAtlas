# Miniature camera lens, 7 elements, 3.862 mm, f/2.15

- lens: US10422980B2/embodiment-3
- source: US10422980B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.862
- f_number: 2.15
- half_field_deg: 37.56
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.862 mm at f/2.15, with a half field of
37.56 degrees.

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
- Half field: 37.56 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 2.72 | 0.24 | 1.6355 / 23.97 | 1 in the patent, element 1, asphere |
| 3 | 1.352 | 0.06 | air | 2 in the patent, asphere |
| 4 | 1.815 | 0.47 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 13.277 | 0.07 | air | 4 in the patent, asphere |
| 6 | 11.414 | 0.325 | 1.882 / 37.22 | 5 in the patent, element 3, asphere |
| 7 | -13.033 | 0.306 | air | 6 in the patent, asphere |
| 8 | 2.054 | 0.283 | 1.6509 / 21.52 | 7 in the patent, element 4, asphere |
| 9 | 2.11 | 1.117 | air | 8 in the patent, asphere |
| 10 | -4.071 | 0.544 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.218 | 0.03 | air | 10 in the patent, asphere |
| 12 | 18.541 | 0.642 | 1.5346 / 56.07 | 11 in the patent, element 6, asphere |
| 13 | 7.842 | 0.075 | air | 12 in the patent, asphere |
| 14 | 3.402 | 0.3 | 1.9229 / 20.88 | 13 in the patent, element 7, asphere |
| 15 | 1.391 | 0.446 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -16.462 | -7.8062E-02 | 2.441E-05 | 3.0048E-02 | -2.6393E-02 | 1.3471E-03 | 6.9993E-03 | -2.0721E-03 |
| 3 | -5.0836 | -6.3019E-02 | -8.079E-03 | 3.3326E-02 | -2.0597E-03 | -1.4397E-02 | -5.3137E-03 | 3.2684E-03 |
| 4 | 0.2913 | -1.338E-01 | 5.8145E-02 | -1.1274E-03 | -8.5973E-03 | 5.8804E-03 | -3.9745E-03 | -6.3707E-04 |
| 5 | -156.37 | -7.4907E-02 | 3.7292E-02 | -2.8882E-03 | 5.5825E-03 | -7.044E-03 | 1.2314E-03 | 1.9377E-03 |
| 6 | 50.821 | -3.0066E-02 | 1E-02 | 3.6908E-03 | -4.8563E-03 | -5.3576E-03 | -1.2048E-03 | 8.9456E-04 |
| 7 | 0 | -2.6821E-02 | 3.0291E-02 | -9.6934E-03 | -1.123E-03 | -1.0794E-03 | -1.6521E-03 | -5.4914E-05 |
| 8 | 0.21329 | -1.1995E-01 | 3.1743E-02 | -1.0219E-02 | 7.1402E-03 | -2.5207E-03 | 1.9506E-04 | -5.5758E-04 |
| 9 | 0.19997 | -8.8557E-02 | 2.2619E-03 | 1.5538E-03 | 2.7878E-03 | -2.8069E-04 | -8.6132E-04 | -1.2717E-04 |
| 10 | 5.2579 | 1.5553E-02 | 1.8881E-02 | -5.8993E-03 | -3.7111E-04 | 9.7046E-05 | 8.1744E-05 | -1.0508E-05 |
| 11 | -3.5454 | -3.4649E-02 | 3.3674E-02 | -4.376E-03 | -6.4904E-04 | 2.4946E-05 | 6.534E-06 | 1.1638E-05 |
| 12 | 59.99 | -1.7766E-02 | 2.4309E-03 | 1.827E-04 | 2.0225E-05 | -2.9371E-05 | 4.1639E-06 | -2.1274E-07 |
| 13 | 5.0969 | -1.1207E-02 | -3.4924E-03 | 4.5852E-05 | -2.0641E-05 | 4.0731E-06 | -8.554E-07 | 6.8646E-08 |
| 14 | -12.568 | -3.1605E-02 | -7.0748E-04 | 2.6584E-04 | -3.8795E-06 | -4.5296E-06 | -1.8835E-07 | 6.0136E-08 |
| 15 | -5.4097 | -3.8783E-02 | 5.4629E-03 | -3.6748E-04 | -2.47E-06 | 1.0737E-06 | 5.5312E-08 | -1.146E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.862 | mm | 0.0154 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.508 | mm | 0.0361 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.909 | mm | 0.0553 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 39.198 | mm | 0.314 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.034 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -25.88 | mm | 0.207 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.724 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.56 deg | 2.994 | mm | 0.0599 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful values** `f_element4` (calculated 39.7329), `f_element7` (calculated -2.74637): the
  high-dispersion element comes out about 1% stronger than printed, as if the patent computed it at
  another wavelength (about 555 nm) than the d-line index.
