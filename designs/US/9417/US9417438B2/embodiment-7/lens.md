# Wide-angle lens, 5 elements, 1.67 mm, f/2.07

- lens: US9417438B2/embodiment-7
- source: US9417438B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.67
- f_number: 2.07
- half_field_deg: 46.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.67 mm at f/2.07, with a half field of 46.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.668 | 0.304 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.383 | 0.354 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 12.74 | 0.392 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.356 | 0.03 | air | asphere |
| 6 | 2.518 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.713 | 0.124 | air | asphere |
| 8 | -4.041 | 0.732 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.566 | 0.03 | air | asphere |
| 10 | 0.914 | 0.27 | 1.639 / 23.5 | element 5, asphere |
| 11 | 0.445 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.394 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -15.073 | 4.763E-01 | -4.3915E-01 | 6.8975E-01 | -2.6464E-01 | 1.7794E-02 | 0 | 0 |
| 2 | 11.637 | 9.5819E-01 | -2.6275E+00 | 9.9575E+00 | -1.5109E+01 | 6.513E+00 | 0 | 0 |
| 4 | 30.998 | -1.0157E-01 | -3.148E+00 | 3.6055E+01 | -2.3885E+02 | 4.4466E+02 | 0 | 0 |
| 5 | 10.33 | -1.0781E+00 | 1.5465E+00 | 3.5003E+00 | -2.8964E+01 | 2.6452E+01 | 0 | 0 |
| 6 | -3.5762 | -1.0518E+00 | -1.6845E+00 | 2.4828E+01 | -1.0018E+02 | 1.9271E+02 | -1.3934E+02 | 0 |
| 7 | -3.5817 | 2.2954E-01 | -4.3746E+00 | 1.9882E+01 | -4.7261E+01 | 5.7542E+01 | -2.7582E+01 | 0 |
| 8 | 0.32665 | 8.5629E-01 | -3.0347E+00 | 7.4471E+00 | -5.8438E+00 | -1.1151E+01 | 2.5712E+01 | -1.4728E+01 |
| 9 | -1.7372 | 6.2278E-01 | -4.2714E+00 | 1.5599E+01 | -3.6966E+01 | 5.4407E+01 | -4.1409E+01 | 1.2219E+01 |
| 10 | -4.114 | -7.2931E-01 | 7.8097E-01 | -1.8398E+00 | 3.5116E+00 | -3.6643E+00 | 1.9355E+00 | -4.038E-01 |
| 11 | -3.6431 | -4.6825E-01 | 2.8856E-01 | -2.576E-02 | -1.412E-01 | 1.2941E-01 | -5.1642E-02 | 8.0737E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.67 | mm | 0.00668 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -38.76 | mm | 0.31 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.44 | mm | 0.0755 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.13 | mm | 0.00904 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.75 | mm | 0.014 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
