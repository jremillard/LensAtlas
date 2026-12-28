# Camera lens, 7 elements, 15.768 mm, f/1.4

- lens: US10359606B2/embodiment-5
- source: US10359606B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.768
- f_number: 1.4
- half_field_deg: 25
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 15.768 mm at
f/1.4, with a half field of 25 degrees.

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
- Half field: 25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -3.006 | air | stop |
| 2 | 6.623069803 | 4.431 | 1.565 / 58 | element 1, asphere |
| 3 | -1149.927673 | 0.05 | air | asphere |
| 4 | 9.052405475 | 0.598 | 1.661 / 20.4 | element 2, asphere |
| 5 | 5.056289251 | 0.644 | air | asphere |
| 6 | 5.101625621 | 0.461 | 1.565 / 58 | element 3, asphere |
| 7 | 4.680607052 | 1.223 | air | asphere |
| 8 | 6.60492247 | 0.908 | 1.514 / 56.8 | element 4, asphere |
| 9 | 7.473464219 | 1.606 | air | asphere |
| 10 | 175.3482865 | 1.053 | 1.583 / 30.2 | element 5, asphere |
| 11 | -19.92015517 | 1.323 | air | asphere |
| 12 | 51.42816828 | 2.193 | 1.661 / 20.4 | element 6, asphere |
| 13 | -11.2753669 | 0.312 | air | asphere |
| 14 | -5.538332938 | 0.662 | 1.583 / 30.2 | element 7, asphere |
| 15 | 42.90385452 | 0.1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 2.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.1004667 | 2.763284E-06 | -9.436319E-07 | 7.01184E-08 | -1.459276E-09 |
| 3 | 50 | 1.136226E-04 | -3.162127E-06 | 7.352234E-08 | 2.161122E-10 |
| 4 | -7.862352 | -9.941759E-04 | 1.2685E-05 | 8.519317E-07 | -1.57131E-08 |
| 5 | 0.1846433 | -2.769078E-03 | 1.603876E-05 | -4.37839E-07 | 2.559813E-08 |
| 6 | -0.002248921 | -3.186859E-03 | -3.380528E-05 | 7.537201E-07 | 9.623212E-08 |
| 7 | -0.08811608 | -4.132631E-03 | 1.943385E-06 | 1.431848E-06 | 3.978727E-08 |
| 8 | -1.155967 | -9.78103E-04 | -3.096365E-05 | 5.683907E-07 | 2.196053E-08 |
| 9 | -1.046906 | -9.624904E-04 | -4.535146E-05 | 8.336764E-07 | -2.805849E-08 |
| 10 | 50 | -1.315187E-03 | 3.00077E-06 | -1.792908E-06 | 9.823424E-08 |
| 11 | 12.64509 | -2.160447E-03 | 6.304523E-05 | -2.453654E-06 | 1.090221E-07 |
| 12 | -50 | -2.690504E-03 | -4.575391E-05 | -8.947604E-08 | -6.898419E-08 |
| 13 | 1.886986 | 3.399276E-04 | -3.788293E-05 | -1.746756E-07 | 1.632127E-08 |
| 14 | -2.410413 | 8.437972E-04 | 4.129129E-06 | -7.844956E-08 | -5.181672E-09 |
| 15 | 13.80577 | -8.381687E-04 | 6.032284E-06 | 6.795819E-08 | -3.675863E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.7677 | mm | 0.0631 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 11.635 | mm | 0.0931 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -18.271 | mm | 0.146 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -165.755 | mm | 1.33 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 81.309 | mm | 0.65 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 30.561 | mm | 0.244 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 14.066 | mm | 0.113 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -8.322 | mm | 0.0666 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 25 deg | 7.5 | mm | 0.15 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
- **Doubtful values** `f_element2` (calculated -18.4256), `f_element6` (calculated 14.1881):
  patent's element focal lengths are at 555 nm, the table index is at the d line (about 1%
  difference).
