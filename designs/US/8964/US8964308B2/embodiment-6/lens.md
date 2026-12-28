# Miniature camera lens, 5 elements, 3.75 mm, f/2.2

- lens: US8964308B2/embodiment-6
- source: US8964308B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.2
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.75 mm at f/2.2, with a
half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 2.574 | 0.98 | 1.565 / 58 | element 1, asphere |
| 3 | -3.022 | 0.042 | air | asphere |
| 4 | 4.074 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.635 | 0.488 | air | asphere |
| 6 | -8.797 | 0.474 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.376 | 0.275 | air | asphere |
| 8 | -0.831 | 0.288 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.038 | 0.041 | air | asphere |
| 10 | 2.426 | 1.196 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.502 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.68741 | -2.1093E-02 | -8.6546E-03 | -2.3588E-02 | -1.6377E-02 | 6.9756E-02 | -6.004E-02 | 0 |
| 3 | -12.927 | -9.3989E-02 | 8.6393E-02 | -8.2388E-02 | -1.0504E-02 | 2.658E-02 | -7.2912E-03 | 0 |
| 4 | -58.663 | -9.5962E-02 | 1.2302E-01 | 4.75E-03 | -1.2047E-01 | 4.993E-02 | 4.0711E-03 | 0 |
| 5 | -7.5406 | -1.2656E-02 | 1.5729E-03 | 1.6174E-01 | -2.5646E-01 | 1.6011E-01 | -4.3749E-02 | 0 |
| 6 | -23.711 | -7.1568E-02 | -4.1632E-02 | 4.6122E-03 | 1.1784E-02 | 1.4734E-02 | 6.0069E-02 | -4.7295E-02 |
| 7 | 2.0783 | -2.1091E-02 | -2.859E-02 | 2.3489E-02 | 3.157E-02 | -3.0253E-03 | -7.5129E-05 | -8.1514E-04 |
| 8 | -3.7948 | -5.5449E-02 | -1.5747E-02 | 1.1964E-01 | -4.7588E-02 | -7.3243E-03 | 2.745E-03 | 7.5837E-04 |
| 9 | -0.78991 | 1.5423E-01 | -4.1442E-02 | 2E-02 | 9.3439E-03 | -3.2197E-03 | -2.5865E-03 | 7.8274E-04 |
| 10 | -39.736 | -1.2747E-01 | 6.7716E-02 | -4.1144E-02 | 2.098E-02 | -5.8996E-03 | 8.2331E-04 | -4.5463E-05 |
| 11 | -7.3465 | -4.5932E-02 | 1.9403E-02 | -8.0358E-03 | 2.2378E-03 | -3.9023E-04 | 3.6985E-05 | -1.4264E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.43 | mm | 0.0354 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.83 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.23 | mm | 0.114 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.32 | mm | 0.107 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
