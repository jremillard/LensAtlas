# Miniature camera lens, 6 elements, 8.61 mm, f/2.75

- lens: US10698178B2/embodiment-9
- source: US10698178B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.75
- half_field_deg: 16.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.61 mm at f/2.75, with a half field of 16.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -46.989 | 0.25 | 1.669 / 19.4 | element 1, asphere |
| 2 | -131.427 | 0.02 | air | asphere |
| 3 | -86.006 | 0.262 | 1.544 / 56 | element 2, asphere |
| 4 | -200 | 0.511 | air | asphere |
| 5 | infinity | -0.491 | air | stop |
| 6 | 2.507 | 1.208 | 1.544 / 56 | element 3, asphere |
| 7 | -7.499 | 0.06 | air | asphere |
| 8 | -4.152 | 0.446 | 1.65 / 21.8 | element 4, asphere |
| 9 | 3.381 | 0.205 | air | asphere |
| 10 | 1.673 | 0.491 | 1.669 / 19.4 | element 5, asphere |
| 11 | 3.474 | 1.932 | air | asphere |
| 12 | -2.454 | 0.25 | 1.544 / 56 | element 6, asphere |
| 13 | -5.864 | 2.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.547 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | -1.3529E-02 | 3.3758E-04 | 1.0609E-03 | -2.0772E-04 | 0 | 0 | 0 |
| 2 | 90 | 1.6136E-02 | -1.7753E-02 | 7.7218E-03 | -1.1237E-03 | 0 | 0 | 0 |
| 3 | 36.695 | 3.2603E-02 | -2.7916E-02 | 1.1251E-02 | -1.7293E-03 | 0 | 0 | 0 |
| 4 | 90 | -1.5564E-02 | 6.9253E-03 | 1.4802E-03 | -6.5683E-04 | 0 | 0 | 0 |
| 6 | -0.7005 | -1.5823E-02 | 2.3231E-03 | 1.0803E-03 | -2.9949E-04 | -3.1142E-05 | 0 | 0 |
| 7 | 4.876 | 1.0609E-01 | -1.1474E-01 | 5.0363E-02 | -1.0579E-02 | 8.6964E-04 | 0 | 0 |
| 8 | -0.93065 | 1.4164E-01 | -4.1677E-02 | -3.491E-03 | 4.2723E-03 | -5.5062E-04 | 0 | 0 |
| 9 | -47.182 | -8.0134E-02 | 2.2582E-01 | -1.371E-01 | 3.5335E-02 | -3.6446E-03 | 0 | 0 |
| 10 | -1.0779 | -2.6075E-01 | 2.6886E-01 | -1.1293E-01 | 5.883E-03 | 1.7324E-02 | -5.4874E-03 | 0 |
| 11 | 5.3579 | -6.11E-02 | -3.2009E-02 | 1.9175E-01 | -2.3197E-01 | 1.3856E-01 | -3.2553E-02 | 0 |
| 12 | 0.64811 | -7.6884E-02 | 4.0535E-02 | -1.2454E-02 | 5.0464E-03 | -1.5633E-03 | 3.1379E-04 | -1.5523E-06 |
| 13 | 7.9529 | -6.7987E-02 | 4.5038E-02 | -2.5937E-02 | 1.4873E-02 | -6.2181E-03 | 1.4976E-03 | -1.4837E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -109.44 | mm | 0.876 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -277.59 | mm | 2.22 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.61 | mm | 0.0289 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.35 | mm | 0.0348 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.96 | mm | 0.0637 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
