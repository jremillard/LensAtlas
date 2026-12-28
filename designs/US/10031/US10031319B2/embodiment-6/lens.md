# Miniature camera lens, 6 elements, 3.225 mm, f/1.2

- lens: US10031319B2/embodiment-6
- source: US10031319B2
- example: Embodiment 6, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.225
- f_number: 1.2
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.225 mm at
f/1.2, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.31185772 | 7.502 | 1.661 / 20.4 | element 1, asphere |
| 2 | 7.463590564 | 5.278 | air | asphere |
| 3 | 83.06630897 | 1.268 | 1.565 / 58 | element 2, asphere |
| 4 | 3.895236001 | 3.078 | air | asphere |
| 5 | 29.67245586 | 15.771 | 1.661 / 20.4 | element 3, asphere |
| 6 | 10.28422833 | 0.445 | air | asphere |
| 7 | infinity | -0.395 | air | stop |
| 8 | 7.569163454 | 4.107 | 1.565 / 58 | element 4, asphere |
| 9 | -6.459440511 | 2.168 | air | asphere |
| 10 | 7.958298001 | 7.923 | 1.565 / 58 | element 5, asphere |
| 11 | -15.62497503 | 0.424 | air | asphere |
| 12 | 11.57798646 | 1.088 | 1.607 / 26.6 | element 6, asphere |
| 13 | 7.179551234 | 0.45 | air | asphere |
| 14 | infinity | 0.85 | 1.517 / 64.13 |  |
| 15 | infinity | 0.043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.02454951 | 4.17971E-05 | -1.57375E-07 | 5.716278E-10 | -5.736341E-12 |
| 2 | -0.3675013 | 3.904135E-04 | -1.65558E-06 | -1.108715E-08 | 9.177271E-11 |
| 3 | 48.37454 | 1.855671E-06 | -3.827298E-07 | 1.73088E-09 | 1.968384E-10 |
| 4 | -1.340629 | 5.97966E-04 | 1.766548E-05 | 3.197844E-08 | -1.108824E-08 |
| 5 | -29.61382 | -3.751922E-04 | -6.171281E-07 | -1.748656E-07 | -1.905137E-08 |
| 6 | -33.23318 | 2.137938E-03 | -9.820087E-05 | 3.9927E-07 | 2.746124E-07 |
| 8 | -17.69298 | 2.398557E-03 | -1.802233E-04 | 3.500377E-06 | 8.176164E-08 |
| 9 | 0.4582609 | 9.582553E-04 | -4.12374E-05 | 1.642442E-06 | -6.905582E-08 |
| 10 | -1.075606 | 9.082603E-04 | -4.079009E-05 | 1.525297E-06 | -4.032515E-08 |
| 11 | 8.662679 | 2.230223E-03 | -1.620592E-04 | -3.323095E-05 | 2.387815E-06 |
| 12 | -48.56837 | -3.215774E-03 | 1.495148E-05 | -2.106397E-04 | 1.809508E-05 |
| 13 | 2.327291 | -1.08574E-02 | -1.211607E-04 | -3.431911E-05 | 8.619341E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.225 | mm | 0.0129 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -74.61 | mm | 0.597 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.25 | mm | 0.058 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -34.99 | mm | 0.28 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 6.88 | mm | 0.055 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10.59 | mm | 0.0847 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -34.13 | mm | 0.273 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.5 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, distance to the image, aspheric terms.
- The aspheric table header '8 10 11 12 13 14' is a misprint of 8 to 13 (14 is the flat filter).
