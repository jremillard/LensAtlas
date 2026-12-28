# Telephoto lens, 5 elements, 15.01 mm, f/3.25

- lens: US12181730B2/embodiment-7
- source: US12181730B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.01
- f_number: 3.25
- half_field_deg: 8.6
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 15.01 mm at f/3.25, with a half field of 8.6 degrees.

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
- Half field: 8.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.731 | air | stop |
| 2 | 3.99 | 1.446 | 1.544 / 56 | element 1, asphere |
| 3 | -12.728 | 0.152 | air | asphere |
| 4 | 22.232 | 0.468 | 1.584 / 28.2 | element 2, asphere |
| 5 | 2.629 | 0.563 | air | asphere |
| 6 | -11.314 | 0.918 | 1.544 / 56 | element 3, asphere |
| 7 | -4.221 | 0.03 | air | asphere |
| 8 | 8.497 | 0.361 | 1.713 / 12.4 | element 4, asphere |
| 9 | 10.323 | 0.188 | air | asphere |
| 10 | 2.081 | 0.33 | 1.544 / 56 | element 5, asphere |
| 11 | 1.633 | 1.68 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 8.264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.89293 | -1.6796E-03 | -1.8916E-04 | -4.9612E-06 | -2.5445E-06 | 0 | 0 | 0 |
| 3 | 0 | 9.7431E-03 | -1.747E-03 | 7.5215E-04 | -1.3232E-04 | 9.0012E-06 | 0 | 0 |
| 4 | 77.972 | -3.0202E-02 | 7.848E-03 | -1.0553E-04 | -3.0154E-04 | 5.1074E-05 | -2.8727E-06 | 0 |
| 5 | -0.53791 | -4.1094E-02 | 6.3955E-03 | 3.755E-04 | -1.4108E-04 | -8.5566E-08 | -1.1579E-07 | 0 |
| 6 | 0 | 2.8768E-02 | -1.064E-02 | 3.2593E-03 | -3.4667E-04 | 1.4747E-05 | -7.646E-07 | 0 |
| 7 | 0.37993 | 2.5902E-02 | -7.6696E-03 | 2.0284E-03 | -2.6888E-04 | 3.3269E-05 | -2.013E-06 | 0 |
| 8 | -16.399 | 4.5855E-03 | -1.0318E-02 | 2.8962E-03 | -4.8978E-04 | 1.9175E-04 | -4.4651E-05 | 2.9714E-06 |
| 9 | 21.37 | -5.7683E-03 | -1.086E-02 | 4.7306E-03 | -1.2326E-03 | 2.6855E-04 | -3.4672E-05 | 9.6111E-07 |
| 10 | -0.17538 | -9.0893E-02 | 9.8031E-03 | 3.0032E-04 | -1.4469E-03 | 5.1843E-04 | -7.9969E-05 | 3.985E-06 |
| 11 | -1.9062 | -7.2459E-02 | 2.5519E-02 | -9.3248E-03 | 2.4483E-03 | -3.6467E-04 | 2.2886E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.01 | mm | 0.06 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.15 | mm | 0.0412 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.84 | mm | 0.0947 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 62.23 | mm | 0.498 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.83 | mm | 0.151 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
