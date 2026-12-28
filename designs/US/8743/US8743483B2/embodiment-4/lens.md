# Miniature camera lens, 6 elements, 3.38 mm, f/2.4

- lens: US8743483B2/embodiment-4
- source: US8743483B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.4
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.38 mm at f/2.4, with a half field of
39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.739 | 0.243 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.364 | 0.167 | air | asphere |
| 3 | infinity | -0.113 | air | stop |
| 4 | 1.364 | 0.447 | 1.542 / 62.9 | element 2, asphere |
| 5 | 22.925 | 0.62 | air | asphere |
| 6 | -2.071 | 0.33 | 1.64 / 23.3 | element 3, asphere |
| 7 | -7.02 | 0.121 | air | asphere |
| 8 | 2.851 | 0.496 | 1.544 / 55.9 | element 4, asphere |
| 9 | 9.73 | 0.212 | air | asphere |
| 10 | -27.789 | 0.406 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.42 | 0.193 | air | asphere |
| 12 | 3.278 | 0.413 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.822 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.212 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.9361 | -4.3241E-02 | -2.353E-02 | 2.3902E-02 | -9.7529E-02 | 9.5146E-02 | -2.7874E-02 | 0 |
| 2 | -1.0116 | -1.7893E-01 | -1.763E-02 | 9.1137E-02 | -2.3692E-01 | 2.7131E-01 | -1.0677E-01 | 0 |
| 4 | -1.7916 | -2.6502E-02 | -9.9954E-04 | 1.6302E-02 | 3.0709E-02 | -1.3152E-01 | 0 | 0 |
| 5 | -1 | -2.8198E-02 | -8.949E-03 | -7.975E-02 | 1.0903E-01 | -1.9632E-01 | 0 | 0 |
| 6 | 2.8784 | -8.9347E-02 | -3.0132E-02 | -1.5805E-01 | 6.3563E-01 | -5.6597E-01 | 1.2807E-01 | 0 |
| 7 | 6.497 | -1.1055E-01 | -1.5533E-01 | 2.4902E-01 | -7.2215E-02 | 1.3599E-02 | -4.9999E-03 | 0 |
| 8 | -0.45808 | -3.4694E-02 | -1.6381E-01 | 1.2506E-01 | -1.6408E-02 | -1.6804E-02 | 5.3584E-03 | 0 |
| 9 | -20 | 1.4528E-01 | -3.5046E-01 | 1.8604E-01 | 4.5359E-03 | -4.0498E-02 | 1.4382E-02 | -1.5684E-03 |
| 10 | 9.706 | 3.5369E-01 | -3.4228E-01 | 1.3114E-01 | -1.4384E-02 | -7.4001E-03 | 2.8296E-03 | -2.8649E-04 |
| 11 | -2.6336 | 4.4905E-01 | -2.7727E-01 | 7.8462E-02 | -8.1178E-03 | -1.0549E-03 | 3.1026E-04 | -1.811E-05 |
| 12 | -7.8542 | -1.9006E-01 | 5.5811E-02 | 1.8825E-02 | -1.4737E-02 | 3.4398E-03 | -3.5188E-04 | 1.3193E-05 |
| 13 | -4.1431 | -1.4718E-01 | 9.2791E-02 | -4.0601E-02 | 1.1E-02 | -1.8353E-03 | 1.7439E-04 | -7.1406E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -15.42 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.71 | mm | 0.0377 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 7.23 | mm | 0.0578 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
