# Miniature camera lens, 6 elements, 5.71 mm, f/2.48

- lens: US9857563B2/embodiment-3
- source: US9857563B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.71
- f_number: 2.48
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image system, image
capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 5.71 mm at f/2.48, with a half field of 21.5 degrees.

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
- Half field: 21.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.048 | 0.811 | 1.544 / 55.9 | element 1, asphere |
| 2 | -6.35 | -0.045 | air | asphere |
| 3 | infinity | 0.141 | air | stop |
| 4 | 97.465 | 0.738 | 1.584 / 28.2 | element 2, asphere |
| 5 | 4.071 | 0.2 | air | asphere |
| 6 | -40.817 | 0.239 | 1.66 / 20.4 | element 3, asphere |
| 7 | 3.204 | 0.322 | air | asphere |
| 8 | 7.595 | 0.951 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.843 | 0.041 | air | asphere |
| 10 | -10.667 | 0.263 | 1.639 / 23.5 | element 5, asphere |
| 11 | 15.169 | 1 | air | asphere |
| 12 | 100 | 0.404 | 1.515 / 56.5 | element 6, asphere |
| 13 | 3.842 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.22857 | -7.3717E-03 | -1.9087E-03 | -5.0346E-03 | 1.5486E-03 | -1.0236E-03 | 0 | 0 |
| 2 | -67.134 | -2.8461E-03 | -2.9413E-02 | 3.3842E-02 | -1.7973E-02 | 3.4189E-03 | 0 | 0 |
| 4 | 90 | 6.8087E-03 | -5.3022E-02 | 6.7998E-02 | -2.5324E-02 | -1.1036E-03 | 2.2119E-03 | 0 |
| 5 | 12.779 | -5.8402E-02 | -5.6754E-02 | 1.8697E-01 | -2.9249E-01 | 2.1121E-01 | -9.2786E-02 | 0 |
| 6 | -90 | 6.2217E-02 | 4.8993E-02 | -1.4463E-01 | 1.3948E-01 | -2.4904E-01 | 2.4224E-01 | -1.1532E-01 |
| 7 | -2.7254 | 8.6996E-02 | 1.5347E-01 | -2.2148E-01 | 8.8552E-02 | -1.0975E-02 | 0 | 0 |
| 8 | -90 | -2.5374E-02 | 7.1185E-02 | -7.0144E-02 | 4.2304E-02 | -8.5424E-03 | 0 | 0 |
| 9 | -65.068 | -1.259E-01 | 3.0115E-02 | 2.8319E-02 | -1.4039E-01 | 1.693E-01 | -9.0076E-02 | 1.8377E-02 |
| 10 | 62.978 | 7.1611E-02 | -2.5572E-01 | 3.2218E-01 | -3.5585E-01 | 2.931E-01 | -1.4081E-01 | 2.7763E-02 |
| 11 | 90 | 3.1635E-02 | -4.6334E-02 | -4.3309E-02 | 1.2157E-01 | -9.2802E-02 | 3.0778E-02 | -3.8432E-03 |
| 12 | -66.64 | -1.601E-01 | 1.4707E-01 | -1.7303E-01 | 1.2273E-01 | -4.481E-02 | 8.1131E-03 | -5.8075E-04 |
| 13 | -90 | -2.1763E-02 | -4.576E-02 | 3.1148E-02 | -1.4583E-02 | 5.0716E-03 | -1.0097E-03 | 8.1498E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.71 | mm | 0.0228 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.29 | mm | 0.0583 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.49 | mm | 0.0359 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.13 | mm | 0.033 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.77 | mm | 0.0782 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.78 | mm | 0.0622 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
