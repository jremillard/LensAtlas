# Camera lens, 6 elements, 10.603 mm, f/1.7998

- lens: US12242135B2/table-9
- source: US12242135B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.603
- f_number: 1.7998
- half_field_deg: 28.66
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Imaging lens system". It has 6
elements and 4 aspheric surfaces. The focal length is 10.603 mm at f/1.8, with a half field of 28.66
degrees.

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
- Half field: 28.665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 2.669 | 1.776 / 49.6 | element 1 |
| 2 | 16.155 | 1.139 | air |  |
| 3 | -20.453 | 0.75 | 1.593 / 42.8 | element 2, asphere |
| 4 | 6 | 3.94 | air | asphere |
| 5 | infinity | 0.625 | air | stop |
| 6 | 12.275 | 1.676 | 1.823 / 43 | element 3 |
| 7 | -29.631 | 1.733 | air |  |
| 8 | 10.154 | 3.788 | 1.751 / 46.2 | element 4 |
| 9 | -6.338 | 0.75 | 1.792 / 24.2 | element 5 |
| 10 | 22.46 | 4.33 | air |  |
| 11 | 18.087 | 2.45 | 1.585 / 61 | element 6, asphere |
| 12 | 29.05 | 0.52 | air | asphere |
| 13 | infinity | 0.4 | 1.519 / 64.2 |  |
| 14 | infinity | 0.562 | air |  |
| 15 | infinity | 0.4 | 1.519 / 64.2 |  |
| 16 | infinity | 1.178 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 9.86586 | 2.79998E-04 | 1.76888E-07 | 1.16564E-07 | 0 | 0 |
| 4 | -1.1536 | 5.30376E-04 | -1.39688E-06 | 1.37576E-07 | 0 | 0 |
| 11 | 0 | -2.77754E-03 | -1.44029E-04 | -9.73554E-07 | 4.92115E-07 | -7.3214E-08 |
| 12 | 16.8552 | -2.30918E-03 | -1.18256E-04 | 3.79047E-06 | -1.0365E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.6029 | mm | 0.0424 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.4288 | mm | 0.227 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.7388 | mm | 0.0619 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.7442 | mm | 0.086 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.7641 | mm | 0.0461 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.1698 | mm | 0.0494 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 75.6678 | mm | 0.605 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 28.665 deg | 5.143 | mm | 0.103 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, aspheric terms.
- Short coefficient rows lose their column positions in the text; they are read as belonging to S11
  and S12 (row E: S11), which ray tracing supports.
- **Doubtful value** `ih` (calculated 5.34202): ImgH 5.143 is printed for DFOV 57.33, but the real
  chief ray at 28.665 deg lands at about 5.34.
- Index: the patent calls the index Nd, but 2 of the 7 materials are known glasses or plastics that
  have this index for green light (546 to 555 nm), and none fits the d line. For example, 1.519 is
  the glass or plastic with 1.51680 at the d line. So the line named in the patent is probably
  wrong. It is kept here as printed.
