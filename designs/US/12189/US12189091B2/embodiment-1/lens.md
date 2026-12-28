# Wide-angle lens, 7 elements, 2.01 mm, f/2

- lens: US12189091B2/embodiment-1
- source: US12189091B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.01
- f_number: 2
- half_field_deg: 93.92
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical lens assembly and photographing module". It has 7
elements and 10 aspheric surfaces. The focal length is 2.01 mm at f/2, with a half field of 93.92
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 93.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.802 | 0.823 | 1.773 / 49.6 | element 1 |
| 2 | 3.541 | 1.325 | air |  |
| 3 | 3.396 | 0.59 | 1.544 / 56 | element 2, asphere |
| 4 | 1.839 | 1.279 | air | asphere |
| 5 | 23.556 | 2.753 | 1.636 / 24 | element 3, asphere |
| 6 | -14.933 | 0.168 | air | asphere |
| 7 | infinity | -0.022 | air | stop |
| 8 | 2.643 | 1.103 | 1.544 / 56 | element 4, asphere |
| 9 | -1.938 | 0.036 | air | asphere |
| 10 | -13.081 | 0.388 | 1.636 / 24 | element 5, asphere |
| 11 | 1.899 | 0.198 | air | asphere |
| 12 | 5.342 | 1.629 | 1.729 / 54.7 | element 6 |
| 13 | -3.474 | 0.89 | air |  |
| 14 | 19.944 | 0.756 | 1.636 / 24 | element 7, asphere |
| 15 | 2.412 | 0.467 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -4.6287 | -3.5708E-03 | -3.9805E-05 | -1.3563E-05 | 2.7907E-06 | -4.8223E-08 | -7.0445E-09 | -2.2455E-10 |
| 4 | -1.0475 | -3.6519E-03 | 3.7466E-03 | -1.4827E-03 | 4.7678E-04 | -5.0216E-05 | -1.7204E-05 | 3.9686E-06 |
| 5 | 114.29 | -3.6943E-03 | 1.9096E-04 | 1.9494E-04 | 1.9494E-04 | -2.2448E-05 | 3.5509E-06 | -2.63E-07 |
| 6 | 14.317 | -4.1687E-02 | 5.1585E-02 | -3.1515E-02 | 1.4097E-02 | -3.7055E-03 | 2.5455E-03 | -3.8611E-04 |
| 8 | -9.8409 | 6.7118E-03 | 1.8092E-02 | -1.5556E-02 | -1.753E-03 | 6.8534E-03 | 5.0094E-04 | -1.1059E-03 |
| 9 | -6.09 | -3.5605E-02 | -4.1803E-02 | 3.8691E-02 | -8.1102E-03 | -3.3662E-03 | 2.9552E-04 | 1.2419E-03 |
| 10 | 85.511 | -9.1372E-02 | 2.8896E-02 | -6.7686E-03 | 3.4699E-03 | -1.7549E-04 | 1.9345E-04 | 1.1724E-04 |
| 11 | -9.5454 | 2.1798E-05 | 4.2481E-03 | -6.6301E-04 | -1.2962E-04 | 4.8303E-05 | 3.3059E-05 | -9.7862E-06 |
| 14 | -1084.9 | -5.9878E-02 | 4.914E-03 | -3.4628E-04 | -4.2526E-04 | 2.9889E-05 | 2.0087E-05 | -5.1272E-06 |
| 15 | -9.9502 | -2.034E-02 | 2.549E-03 | -2.4711E-04 | -9.2626E-07 | 3.3331E-07 | 1.336E-07 | -1.571E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.01 | mm | 0.00804 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.49 | mm | 0.0679 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.7 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.12 | mm | 0.025 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.36 | mm | 0.0349 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
