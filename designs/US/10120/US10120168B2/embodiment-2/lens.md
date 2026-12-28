# Camera lens, 4 elements, 14.83 mm, f/1.6

- lens: US10120168B2/embodiment-2
- source: US10120168B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.83
- f_number: 1.6
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 14.83 mm at f/1.6,
with a half field of 15 degrees.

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
- Half field: 15.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.372 | air | stop |
| 2 | 5.938290845 | 1.5 | 1.544 / 55.96 | element 1, asphere |
| 3 | 8.686181682 | 0.025 | air | asphere |
| 4 | 8.079988806 | 0.403 | 1.66 / 20.4 | element 2, asphere |
| 5 | 5.271911755 | 0.554 | air | asphere |
| 6 | 5.656216466 | 2.231 | 1.544 / 55.96 | element 3, asphere |
| 7 | 31.96761172 | 5.587 | air | asphere |
| 8 | 13.23573939 | 2.547 | 1.66 / 20.4 | element 4, asphere |
| 9 | 7.228268143 | 1.853 | air | asphere |
| 10 | infinity | 0.5 | 1.517 / 64.13 |  |
| 11 | infinity | 1.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -3.793403 | 1.161368E-03 | -5.556517E-05 | 3.052165E-06 | -1.554392E-07 | 9.134185E-10 |
| 3 | 0 | -1.806027E-03 | 2.96319E-05 | -7.088976E-07 | -4.510374E-08 | 4.838283E-10 |
| 4 | 0 | 1.511562E-03 | -1.586178E-04 | 3.393869E-06 | -7.116014E-09 | -7.546699E-10 |
| 5 | 0 | 2.293372E-05 | -8.227715E-05 | 1.311997E-06 | -6.16517E-08 | -2.450212E-09 |
| 6 | 0 | -3.506152E-03 | 1.124016E-04 | -2.538111E-06 | 4.129851E-08 | -2.548543E-09 |
| 7 | 0 | -1.583943E-03 | 1.734787E-05 | 4.011168E-07 | -3.247089E-08 | 2.584187E-09 |
| 8 | 0 | -3.508283E-03 | -2.399801E-04 | 2.832143E-05 | -2.770861E-06 | 9.256482E-08 |
| 9 | -1.890456 | -3.63904E-03 | 4.439825E-05 | -5.741665E-06 | 3.155094E-07 | -4.090998E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.8297 | mm | 0.0593 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 28.836 | mm | 0.231 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -24.172 | mm | 0.193 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.226 | mm | 0.0978 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -28.8 | mm | 0.23 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -24.3748): printed focal lengths are computed at the
  555 nm reference wavelength; the V=20.4 index is a d-line value.
