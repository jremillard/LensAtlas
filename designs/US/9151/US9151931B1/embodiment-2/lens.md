# Miniature camera lens, 5 elements, 4.09 mm, f/2.45

- lens: US9151931B1/embodiment-2
- source: US9151931B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.45
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.09 mm at f/2.45, with a half field of 34.5 degrees.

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
- Half field: 34.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop |
| 2 | 1.536 | 0.472 | 1.535 / 55.7 | element 1, asphere |
| 3 | -45.582 | 0.091 | air | asphere |
| 4 | 5.418 | 0.272 | 1.65 / 21.5 | element 2, asphere |
| 5 | 1.937 | 0.494 | air | asphere |
| 6 | -5.845 | 0.735 | 1.535 / 55.7 | element 3, asphere |
| 7 | -7.229 | 0.389 | air | asphere |
| 8 | 2.038 | 0.533 | 1.544 / 55.9 | element 4, asphere |
| 9 | 64.661 | 0.58 | air | asphere |
| 10 | -2.049 | 0.407 | 1.535 / 55.7 | element 5, asphere |
| 11 | 5.909 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.253 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.24219 | -4.0584E-03 | 9.794E-03 | -2.3033E-02 | -4.5527E-03 | 3.0554E-02 | 6.5113E-03 | -7.2153E-02 |
| 3 | 16.053 | -1.0599E-03 | 3.8731E-02 | -1.8513E-02 | -9.7901E-02 | 2.0572E-02 | 1.0823E-01 | -1.2996E-01 |
| 4 | -89.366 | 3.9092E-03 | 6.3289E-02 | -4.8515E-02 | -6.4478E-02 | -3.2852E-03 | 9.4606E-02 | -6.5448E-02 |
| 5 | -1.1003 | -2.7519E-02 | 1.4389E-01 | -4.224E-02 | -6.0694E-02 | 6.195E-02 | 9.8043E-02 | -8.642E-02 |
| 6 | 31.43 | -1.7439E-01 | 3.2816E-01 | -7.6088E-01 | 7.9413E-01 | 1.6416E-03 | -7.0345E-01 | 4.5073E-01 |
| 7 | 24.024 | -3.1772E-01 | 3.384E-01 | -4.834E-01 | 5.3936E-01 | -4.09E-01 | 1.7717E-01 | -3.2387E-02 |
| 8 | -9.4973 | -6.0256E-02 | -6.5562E-03 | -1.0137E-02 | 2.2765E-03 | -5.1953E-05 | -2.2317E-04 | 6.3609E-05 |
| 9 | -68.733 | 3.0439E-02 | -2.9661E-02 | 4.5977E-03 | 5.7859E-05 | 1.4487E-05 | 1.2982E-06 | -2.1135E-06 |
| 10 | -0.35517 | -3.929E-02 | 5.5357E-02 | -2.2844E-02 | 6.9548E-03 | -1.3206E-03 | 1.3445E-04 | -5.4425E-06 |
| 11 | 3.4082 | -9.8569E-02 | 4.1557E-02 | -1.6635E-02 | 3.8184E-03 | -4.4048E-04 | 2.0145E-05 | 1.7044E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.79 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.78 | mm | 0.0382 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -69.99 | mm | 0.56 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.85 | mm | 0.0308 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.79 | mm | 0.0223 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
