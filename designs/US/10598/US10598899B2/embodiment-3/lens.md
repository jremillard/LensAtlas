# Miniature camera lens, 6 elements, 3.843 mm, f/2

- lens: US10598899B2/embodiment-3
- source: US10598899B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.843
- f_number: 2
- half_field_deg: 39.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
lens". It has 6 elements and 12 aspheric surfaces. The focal length is 3.843 mm at f/2, with a half
field of 39.45 degrees.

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
- Half field: 39.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop in the patent, stop |
| 2 | 1.43095 | 0.571 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 8.47348 | 0.069 | air | 2 in the patent, asphere |
| 4 | 9.26762 | 0.237 | 1.6606 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.1063 | 0.199 | air | 4 in the patent, asphere |
| 6 | 10.79963 | 0.395 | 1.5441 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 16.55943 | 0.123 | air | 6 in the patent, asphere |
| 8 | 7.54832 | 0.297 | 1.6398 / 23.27 | 7 in the patent, element 4, asphere |
| 9 | 4.88656 | 0.269 | air | 8 in the patent, asphere |
| 10 | 7.01352 | 0.556 | 1.5441 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -2.21482 | 0.531 | air | 10 in the patent, asphere |
| 12 | -1.8157 | 0.349 | 1.5441 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 4.04127 | 0.4 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.187 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.12387 | -1.7564E-02 | 1.0869E-01 | -3.2413E-01 | 5E-01 | -4.4666E-01 | 2.0145E-01 | -5.1835E-02 |
| 3 | -67.679 | -1.2837E-01 | 2.2016E-01 | -4.7366E-01 | 1.3087E+00 | -2.4376E+00 | 2.252E+00 | -8.1169E-01 |
| 4 | -39.228 | -1.9407E-01 | 2.8836E-01 | -7.1262E-03 | 2.4867E-01 | -1.6329E+00 | 2.3914E+00 | -1.0941E+00 |
| 5 | -3.6858 | -1.4707E-01 | 4.8424E-01 | -9.771E-01 | 2.0794E+00 | -3.2386E+00 | 2.5664E+00 | -3.996E-01 |
| 6 | -14.209 | -1.2396E-01 | 1.0416E-01 | -9.9619E-01 | 2.3786E+00 | -1.9283E+00 | -1.3858E+00 | 2.3508E+00 |
| 7 | -1062.1 | -3.6571E-01 | 1.0954E+00 | -3.3211E+00 | 5.3354E+00 | -4.8708E+00 | 2.3764E+00 | -4.54E-01 |
| 8 | -117.58 | -6.1002E-01 | 1.5318E+00 | -3.6691E+00 | 5.616E+00 | -5.4344E+00 | 3.2891E+00 | -9.9413E-01 |
| 9 | 0.82978 | -5.1907E-01 | 7.7822E-01 | -1.044E+00 | 8.4423E-01 | -2.1249E-01 | -1.0051E-01 | 4.9708E-02 |
| 10 | -60.803 | -1.8677E-01 | 2.0047E-02 | 1.8694E-02 | -5.4403E-02 | 4.6253E-02 | -1.5829E-02 | 2.16E-03 |
| 11 | -5.9224 | -3.4395E-02 | -5.2087E-02 | 7.3349E-02 | -2.7852E-02 | 2.903E-03 | 4.5504E-04 | -9.9737E-05 |
| 12 | -5.0561 | -2.2966E-01 | 1.6954E-01 | -5.7179E-02 | 1.1936E-02 | -1.6863E-03 | 1.495E-04 | -6.0575E-06 |
| 13 | -54.583 | -1.0465E-01 | 6.7731E-02 | -3.0346E-02 | 8.5489E-03 | -1.4884E-03 | 1.4432E-04 | -5.9011E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.843 | mm | 0.0154 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.077 | mm | 0.0246 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.184 | mm | 0.0575 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 55.723 | mm | 0.446 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -22.647 | mm | 0.181 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.161 | mm | 0.0253 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.255 | mm | 0.018 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.45 deg | 3.16 | mm | 0.0632 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
