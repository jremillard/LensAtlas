# Wide-angle lens, 7 elements, 3.203 mm, f/1.4

- lens: US9989738B2/embodiment-5
- source: US9989738B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.203
- f_number: 1.4
- half_field_deg: 87.66
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 7 elements and 8 aspheric surfaces. The focal length is 3.203 mm at f/1.4,
with a half field of 87.66 degrees.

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
- Half field: 87.6623 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.96097171 | 1.969 | 1.497 / 81.61 | element 1 |
| 2 | 10.39599694 | 6.146 | air |  |
| 3 | -229.3410195 | 1.904 | 1.497 / 81.61 | element 2 |
| 4 | 6.98673679 | 3.623 | air |  |
| 5 | 264.1626899 | 17.991 | 1.497 / 81.61 | element 3 |
| 6 | -12.23887589 | 0.548 | air |  |
| 7 | infinity | -0.033 | air | stop |
| 8 | 7.45194832 | 6.733 | 1.565 / 58 | element 4, asphere |
| 9 | -12.17704173 | 0.92 | air | asphere |
| 10 | -97.08479942 | 1.175 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.997636806 | 0.347 | air | asphere |
| 12 | 7.372512473 | 4.836 | 1.565 / 58 | element 6, asphere |
| 13 | -6.497106817 | 0.672 | air | asphere |
| 14 | 8.655647819 | 1.599 | 1.65 / 21.4 | element 7, asphere |
| 15 | 7.051309567 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.269 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.9643296 | 3.055168E-04 | 1.712946E-06 | 1.610786E-07 | -4.083384E-09 |
| 9 | -34.36577 | 2.552648E-04 | -1.062064E-05 | 1.410686E-08 | -5.601852E-08 |
| 10 | 50 | -2.887487E-03 | 5.453217E-05 | -2.492231E-06 | -7.705239E-08 |
| 11 | -4.006761 | 1.498084E-04 | 1.112795E-05 | -1.03689E-06 | -4.043957E-09 |
| 12 | -4.36359 | 7.930885E-04 | 3.395835E-05 | -3.079624E-06 | 8.110774E-08 |
| 13 | -0.6719681 | -1.539691E-03 | 2.056582E-04 | -1.133207E-05 | 2.683195E-07 |
| 14 | -17.04969 | -2.281472E-03 | -1.044372E-04 | 7.86639E-06 | -4.598509E-07 |
| 15 | -3.156108 | -3.065258E-03 | -9.033167E-05 | 3.455927E-06 | -3.608018E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.2031 | mm | 0.0128 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -24.479 | mm | 0.196 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.575 | mm | 0.109 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.002 | mm | 0.192 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.312 | mm | 0.0745 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.831 | mm | 0.0466 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.973 | mm | 0.0558 | printed | TABLE-US-00015 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -95.882 | mm | 0.767 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element5` (calculated -5.88005): element focal lengths are computed at the
  555 nm reference wavelength, the printed indices are d-line values (about 1% difference for
  high-dispersion material).
