# Miniature camera lens, 5 elements, 2.66 mm, f/2

- lens: US8913329B1/embodiment-5
- source: US8913329B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.66
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.66 mm at f/2, with a half field of 40
degrees.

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
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.253 | 0.465 | 1.544 / 55.9 | element 1, asphere |
| 2 | 4.62 | 0.058 | air | asphere |
| 3 | infinity | 0.155 | air | stop |
| 4 | -4.732 | 0.202 | 1.639 / 23.5 | element 2, asphere |
| 5 | -5.396 | 0.181 | air | asphere |
| 6 | 14.937 | 0.202 | 1.639 / 23.5 | element 3, asphere |
| 7 | 7.365 | 0.145 | air | asphere |
| 8 | -1.518 | 0.681 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.698 | 0.03 | air | asphere |
| 10 | 2.349 | 0.49 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.708 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.306 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -8.3698 | 5.1103E-01 | -6.787E-01 | 9.1192E-01 | -5.4858E-01 | -1.3081E-01 | 1.5632E-01 | 0 |
| 2 | 16.036 | -2.0548E-02 | -3.6764E-02 | -4.8884E-01 | 1.6328E+00 | -2.4191E+00 | 1.4373E+00 | 0 |
| 4 | -0.52595 | -1.1543E-01 | -1.9999E-01 | 8.0874E-01 | -1.8886E+00 | 4.5714E+00 | -3.2379E+00 | 0 |
| 5 | 20 | -2.7406E-01 | -1.7656E-02 | 1.2874E+00 | -6.1393E+00 | 1.5954E+01 | -1.2476E+01 | 0 |
| 6 | 20 | -7.5688E-01 | 1.4736E-01 | -4.3327E+00 | 1.2491E+01 | -9.1126E+00 | 0 | 0 |
| 7 | 17.283 | -1.1685E-01 | -1.4942E+00 | 6.7669E+00 | -1.8397E+01 | 3.0118E+01 | -2.637E+01 | 9.3786E+00 |
| 8 | -30 | -3.524E-01 | 1.4832E+00 | -2.1208E+00 | 8.0739E-01 | 8.7562E-01 | -7.2963E-01 | 0 |
| 9 | -3.4193 | -5.0968E-01 | 9.0582E-01 | -1.5169E+00 | 1.9081E+00 | -1.1153E+00 | 2.3159E-01 | 0 |
| 10 | -30 | -3.3516E-01 | 2.8896E-01 | -1.9031E-01 | 8.4647E-02 | -1.9144E-02 | 1.604E-03 | 0 |
| 11 | -5.094 | -2.2303E-01 | 1.8847E-01 | -1.1628E-01 | 4.2006E-02 | -8.216E-03 | 6.6179E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.66 | mm | 0.0106 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -68.28 | mm | 0.546 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -22.98 | mm | 0.184 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.11 | mm | 0.0169 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
