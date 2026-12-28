# Miniature camera lens, 5 elements, 9.86 mm, f/2.81

- lens: US9989741B1/embodiment-3
- source: US9989741B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.86
- f_number: 2.81
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 9.86 mm at f/2.81, with a half field of 16.7 degrees.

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
- Half field: 16.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.273 | air | stop |
| 2 | 4.418 | 1.635 | 1.545 / 56 | element 1, asphere |
| 3 | -4.865 | 0.079 | air | asphere |
| 4 | -3.702 | 1.712 | 1.584 / 28.2 | element 2, asphere |
| 5 | -18.158 | 0.101 | air | asphere |
| 6 | 20.949 | 1.226 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.693 | 0.348 | air | asphere |
| 8 | 2.108 | 0.604 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.378 | 0.48 | air | asphere |
| 10 | infinity | 0.998 | air |  |
| 11 | -17.848 | 0.554 | 1.511 / 56.8 | element 5, asphere |
| 12 | 11.44 | 1.2 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 1.513 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6998 | -1.9545E-03 | -4.3555E-04 | -5.3752E-04 | 1.6443E-04 | -2.9938E-05 | -3.9526E-06 | 1.118E-06 |
| 3 | -1.6053 | 1.8756E-02 | -1.4278E-02 | 2.0079E-03 | 1.2841E-03 | -7.0749E-04 | 1.4406E-04 | -1.1114E-05 |
| 4 | -0.52333 | 3.7571E-02 | -1.8043E-02 | 4.7545E-03 | 3.1635E-04 | -5.3287E-04 | 1.3968E-04 | -1.2722E-05 |
| 5 | -42.313 | 2.642E-02 | -2.4975E-02 | 1.8598E-02 | -7.7099E-03 | 1.6888E-03 | -1.3783E-04 | 9.9872E-07 |
| 6 | 90 | 1.1941E-02 | -2.2539E-02 | 1.7931E-02 | -7.51E-03 | 1.5041E-03 | -6.2538E-05 | -9.6481E-06 |
| 7 | -89.336 | -2.5531E-02 | 7.9037E-03 | -2.5891E-03 | 1.4749E-04 | 7.1272E-05 | -1.4507E-05 | 1.899E-06 |
| 8 | -4.2921 | -9.6545E-03 | 2.1213E-03 | -4.3511E-03 | 1.6034E-03 | -4.0075E-04 | 2.7344E-05 | 6.6885E-06 |
| 9 | -2.2674 | -4.0731E-03 | 3.9809E-04 | -1.2751E-03 | 3.8878E-04 | 3.1635E-05 | -3.5807E-05 | 1.167E-05 |
| 11 | -48.672 | -5.5752E-02 | 9.2934E-03 | -1.003E-03 | -1.1167E-04 | 1.4148E-04 | -2.6936E-05 | 3.3413E-06 |
| 12 | 24.363 | -5.2486E-02 | 1.0007E-02 | -1.7622E-03 | 4.1022E-06 | 8.7834E-05 | -2.0259E-05 | 1.5806E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.86 | mm | 0.0394 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.53 | mm | 0.0362 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.11 | mm | 0.185 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.07 | mm | 0.153 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -13.56 | mm | 0.108 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
