# Wide-angle lens, 7 elements, 4.906 mm, f/2.04

- lens: US12800883B2/table-9
- source: US12800883B2
- example: Table 9, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.906
- f_number: 2.04
- half_field_deg: 64.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Camera optical lens". It has
7 elements and 4 aspheric surfaces. The focal length is 4.906 mm at f/2.04, with a half field of
64.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.685 behind surface 5, as printed in the patent. The patent counts it from the front of the
  first lens: 5.373 behind surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -5.373 | air | printed place of the stop |
| 2 | -55.699 | 2.001 | 1.5891 / 61.25 | 1 in the patent, element 1 |
| 3 | 2.851 | 1.734 | air | 2 in the patent |
| 4 | -8.145 | 0.953 | 1.81 / 41 | 3 in the patent, element 2, asphere |
| 5 | -55.727 | 0.554 | air | 4 in the patent, asphere |
| 6 | 10.68 | 1.386 | 1.7725 / 49.61 | 5 in the patent, element 3 |
| 7 | -8.445 | 0.487 | air | 6 in the patent |
| 8 | 21.903 | 1.599 | 1.5891 / 61.25 | 7 in the patent, element 4 |
| 9 | -10.083 | 0.271 | air | 8 in the patent |
| 10 | 6.785 | 2.823 | 1.5928 / 68.35 | 9 in the patent, element 5 |
| 11 | -3.603 | 0 | air | 10 in the patent |
| 12 | -3.603 | 0.691 | 1.7847 / 25.72 | 11 in the patent, element 6 |
| 13 | 29.222 | 1.515 | air | 12 in the patent |
| 14 | -76.806 | 2.936 | 1.5891 / 61.16 | 13 in the patent, element 7, asphere |
| 15 | -19.73 | 0.225 | air | 14 in the patent, asphere |
| 16 | infinity | 0.7 | 1.5168 / 64.21 | 15 in the patent |
| 17 | infinity | 2.416 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.6311 | -2.2866E-03 | -1.7002E-02 | 1.5775E-02 | -6.6816E-03 | 8.1778E-04 | 3.6166E-04 | -1.5709E-04 |
| 5 | 121.76 | -5.3236E-03 | -3.6771E-03 | 6.7016E-03 | -5.8538E-03 | 2.9835E-03 | -9.1188E-04 | 1.6444E-04 |
| 14 | 66.028 | -6.3592E-04 | -8.5887E-03 | 5.4286E-03 | -2.1621E-03 | 5.4055E-04 | -8.4622E-05 | 8.0058E-06 |
| 15 | 11.005 | -5.3457E-03 | 2.0403E-04 | -1.293E-04 | 5.232E-05 | -1.2281E-05 | 1.8139E-06 | -1.6992E-07 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 4 | 2.3333E-05 | -1.2549E-06 | 0 |
| 5 | -1.6121E-05 | 6.6229E-07 | 0 |
| 14 | -4.1679E-07 | 9.154E-09 | 0 |
| 15 | 9.7276E-09 | -3.0881E-10 | 4.1537E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.906 | mm | 0.0196 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.532 | mm | 0.0363 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -11.831 | mm | 0.0946 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.281 | mm | 0.0502 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.906 | mm | 0.0952 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.405 | mm | 0.0352 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.022 | mm | 0.0322 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 44.089 | mm | 0.353 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 64.6 deg | 4.4 | mm | 0.088 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
- Corrected on 2026-12-30: the stop is 0.685 behind surface 5; LensAtlas had surface 1 before,
  because the table prints the stop as its first row with a negative distance, and that was read as
  a stop in front of the lens. The text of the patent puts the aperture between the second and the
  third lens, and the printed distance of 5.373 leads there. At half to two thirds of the field the
  light spot is now 12 micrometers (rms radius); before, the light did not get through.
