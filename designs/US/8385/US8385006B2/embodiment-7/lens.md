# Miniature camera lens, 6 elements, 4.68 mm, f/3

- lens: US8385006B2/embodiment-7
- source: US8385006B2
- example: Embodiment 7, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.68
- f_number: 3
- half_field_deg: 31.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.68 mm at f/3, with a
half field of 31.1 degrees.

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
- Half field: 31.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | 2.22582 | 0.604 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.0772 | 0.1 | air | asphere |
| 4 | -6.1131 | 0.3 | 1.583 / 30.2 | element 2, asphere |
| 5 | -11.473 | 0.12 | air | asphere |
| 6 | -15.0984 | 0.514 | 1.614 / 25.6 | element 3, asphere |
| 7 | 4.854 | 0.83 | air | asphere |
| 8 | -3.1528 | 0.653 | 1.53 / 55.8 | element 4, asphere |
| 9 | -2.9728 | 0.07 | air | asphere |
| 10 | 1.76945 | 0.76 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.55647 | 0.15 | air | asphere |
| 12 | 1.88508 | 0.398 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.7966 | 0.7 | air | asphere |
| 14 | infinity | 0.4 | 1.517 / 64.2 |  |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.583973 | -4.14624E-03 | -3.54169E-03 | -1.95943E-02 | -1.24628E-03 | 0 | 0 |
| 3 | -29.8477 | -1.70915E-02 | -3.32882E-02 | -1.34697E-02 | 1.10383E-02 | 0 | 0 |
| 4 | -47.1281 | -5.19255E-03 | -2.46471E-02 | -1.55784E-03 | 1.905E-02 | -2.92656E-03 | 0 |
| 5 | -20.3759 | -6.53804E-04 | -2.06015E-03 | -3.34624E-03 | -4.31693E-03 | 0 | 0 |
| 6 | 92 | -3.89573E-03 | 7.30086E-04 | -1.11769E-03 | -2.82471E-03 | 0 | 0 |
| 7 | 2.48916 | 2.8939E-02 | -3.42085E-02 | 3.77118E-02 | -1.88636E-02 | 4.80075E-03 | 0 |
| 8 | -37.0959 | 3.24609E-02 | -4.2402E-02 | 1.92455E-02 | -4.53275E-03 | -2.2403E-04 | 0 |
| 9 | 0.235999 | -1.38094E-02 | 2.17481E-02 | -4.0265E-03 | -4.99926E-04 | 1.32531E-04 | 0 |
| 10 | -10.0066 | -6.13008E-02 | 1.75182E-02 | -5.06676E-04 | -8.74977E-04 | 1.18803E-04 | -2.30728E-06 |
| 11 | -26.8667 | -2.62884E-02 | 7.49911E-03 | -1.81117E-03 | 1.2793E-04 | -4.19196E-06 | 0 |
| 12 | -44.5133 | -1.3433E-02 | 1.04975E-03 | 1.85372E-05 | 6.27454E-06 | 1.14756E-06 | -2.61808E-07 |
| 13 | -4.77362 | -2.6149E-02 | 2.69538E-03 | -9.63136E-06 | -7.02519E-06 | 4.11247E-07 | -8.37336E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.68 | mm | 0.0187 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.07 | mm | 0.0246 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -22.9 | mm | 0.183 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.92 | mm | 0.0474 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 43.54 | mm | 0.348 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 103.37 | mm | 0.827 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 120.22 | mm | 0.962 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
