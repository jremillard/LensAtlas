# Camera lens, 5 elements, 10.69 mm, f/2.83

- lens: US10802251B2/embodiment-16
- source: US10802251B2
- example: Embodiment 16, TABLE-US-00045 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.69
- f_number: 2.83
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.69 mm at f/2.83, with a half field of 14.6 degrees.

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
- Half field: 14.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.22 | 1.517 / 64.2 |  |
| 2 | infinity | 0.611 | air |  |
| 3 | infinity | -0.431 | air | stop |
| 4 | 3.55 | 1.875 | 1.545 / 56 | element 1, asphere |
| 5 | -3.761 | 0.08 | air | asphere |
| 6 | -2.507 | 1.13 | 1.584 / 28.2 | element 2, asphere |
| 7 | 17.944 | 0.05 | air | asphere |
| 8 | 3.547 | 1.03 | 1.66 / 20.4 | element 3, asphere |
| 9 | 4.677 | 0.044 | air | asphere |
| 10 | infinity | 0.137 | air |  |
| 11 | 12.153 | 0.441 | 1.66 / 20.4 | element 4, asphere |
| 12 | -10.065 | 0.357 | air | asphere |
| 13 | -4.993 | 0.235 | 1.639 / 23.5 | element 5, asphere |
| 14 | 11.694 | 0.2 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 5.22 | 1.517 / 64.2 |  |
| 18 | infinity | 0.994 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 1.4412 | -5.2345E-03 | -2.5537E-03 | 1.2542E-03 | -6.6591E-04 | 1.5396E-04 | -1.6481E-05 | 0 |
| 5 | -2.0084 | 2.246E-02 | -8.0153E-03 | 3.6125E-03 | -1.8841E-03 | 4.2317E-04 | -3.2737E-05 | 0 |
| 6 | -2.0595 | 5.6715E-02 | -2.384E-02 | 8.9829E-03 | -2.7894E-03 | 4.568E-04 | -2.5488E-05 | 0 |
| 7 | 41.827 | 5.6507E-02 | -5.2088E-02 | 1.897E-02 | -1.333E-03 | -8.0616E-04 | 1.5334E-04 | 0 |
| 8 | -0.95776 | 1.0502E-02 | -2.8648E-02 | 7.4603E-03 | 2.4487E-03 | -1.3521E-03 | 1.752E-04 | 0 |
| 9 | 4.9185 | -8.9788E-02 | 4.4448E-02 | -1.6722E-02 | 1.6559E-03 | -3.9334E-04 | 2.6757E-04 | 0 |
| 11 | 12.229 | -1.1924E-01 | 8.7227E-02 | -7.258E-03 | -2.0512E-02 | 6.0102E-03 | 6.3929E-04 | -2.3842E-04 |
| 12 | -28.473 | -7.8898E-02 | 8.5274E-02 | -1.9141E-02 | -1.6152E-02 | 7.7102E-03 | -2.653E-04 | -1.9952E-04 |
| 13 | -4.6562 | -1.2215E-01 | 1.4211E-01 | -1.2374E-01 | 6.123E-02 | -1.8127E-02 | 3.4249E-03 | -3.7964E-04 |
| 14 | 44.032 | -7.8658E-02 | 9.3138E-02 | -9.0391E-02 | 5.4653E-02 | -1.9443E-02 | 3.7639E-03 | -3.1457E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.69 | mm | 0.0428 | printed | TABLE-US-00045 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00045 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00045 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.32 | mm | 0.131 | printed | TABLE-US-00045 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.41 | mm | 0.0673 | printed | TABLE-US-00045 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.45 | mm | 0.0436 | printed | TABLE-US-00045 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
