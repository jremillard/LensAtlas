# Miniature camera lens, 5 elements, 3.54 mm, f/2.04

- lens: US8964308B2/embodiment-3
- source: US8964308B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.54
- f_number: 2.04
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.54 mm at f/2.04, with a
half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 3.133 | 0.531 | 1.565 / 55 | element 1, asphere |
| 3 | -2.454 | 0.03 | air | asphere |
| 4 | 4.734 | 0.235 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.514 | 0.22 | air | asphere |
| 6 | 14.827 | 0.696 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.444 | 0.336 | air | asphere |
| 8 | -0.601 | 0.3 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.901 | 0.03 | air | asphere |
| 10 | 1.752 | 1.181 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.983 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.55 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -31.508 | 8.9011E-02 | -2.0305E-01 | 1.9021E-01 | -1.1567E-01 | -4.5016E-02 | 4.3478E-02 | 0 |
| 3 | -1 | 2.1071E-01 | -3.9973E-01 | 2.6842E-01 | 4.2832E-02 | -2.3753E-01 | 1.1066E-01 | 0 |
| 4 | 1.7858 | -7.513E-02 | 2.2997E-01 | -6.2862E-01 | 8.0487E-01 | -5.1372E-01 | 1.1842E-01 | 0 |
| 5 | -11.389 | -3.0323E-02 | 1.6819E-01 | -4.6482E-01 | 5.0611E-01 | -2.8887E-01 | 6.7151E-02 | 0 |
| 6 | -41.404 | -4.3731E-02 | 3.3496E-02 | 3.1601E-02 | -1.872E-01 | 1.6746E-01 | -4.101E-02 | 0 |
| 7 | -0.18601 | 4.0629E-02 | 1.5041E-02 | -8.4633E-02 | 3.0467E-02 | -1.8286E-02 | 1.2014E-02 | 0 |
| 8 | -3.5651 | -1.8384E-01 | 7.2094E-01 | -1.5293E+00 | 1.6268E+00 | -8.2546E-01 | 1.6061E-01 | 0 |
| 9 | -5.634 | -3.5164E-01 | 8.3352E-01 | -1.2185E+00 | 9.7789E-01 | -3.6412E-01 | 5.0556E-02 | 0 |
| 10 | -8.6713 | -2.9461E-01 | 4.163E-01 | -5.2937E-01 | 4.1433E-01 | -1.9356E-01 | 4.9645E-02 | -5.2863E-03 |
| 11 | -14.379 | -2.0408E-02 | -2.4526E-03 | -4.3724E-04 | 7.4719E-04 | -2.565E-04 | 3.722E-05 | -2.0741E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.54 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.52 | mm | 0.0202 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.61 | mm | 0.0289 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.64 | mm | 0.0371 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.86 | mm | 0.0789 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
