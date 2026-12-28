# Miniature camera lens, 6 elements, 4.563 mm, f/1.8

- lens: US10156700B2/embodiment-6
- source: US10156700B2
- example: Embodiment 6, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.563
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.563 mm at
f/1.8, with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | air |  |
| 2 | infinity | -0.085 | air | stop |
| 3 | 2.579290664 | 0.606 | 1.565 / 58 | element 1, asphere |
| 4 | 7.734889904 | 0.556 | air | asphere |
| 5 | 5.556318651 | 0.253 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.888331595 | 0.269 | air | asphere |
| 7 | 7.728664802 | 0.537 | 1.565 / 58 | element 3, asphere |
| 8 | -22.86501904 | 0.68 | air | asphere |
| 9 | -4.66250381 | 0.743 | 1.565 / 58 | element 4, asphere |
| 10 | -1.962479007 | 0.05 | air | asphere |
| 11 | 2.41460167 | 0.464 | 1.583 / 30.2 | element 5, asphere |
| 12 | 1.782475086 | 0.799 | air | asphere |
| 13 | 2.078176161 | 0.397 | 1.565 / 54.5 | element 6, asphere |
| 14 | 1.366326724 | 0.4 | air | asphere |
| 15 | infinity | 0.2 | 1.517 / 64.13 |  |
| 16 | infinity | 0.445 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -0.196533 | 4.026434E-03 | 2.336774E-03 | -4.089523E-04 | 2.399946E-04 | 0 | 0 |
| 4 | -50 | 1.013456E-02 | -2.971436E-03 | 9.681266E-04 | -3.267278E-04 | 0 | 0 |
| 5 | -19.77522 | -7.128416E-02 | 1.97598E-02 | -6.821332E-03 | 7.49214E-04 | 0 | 0 |
| 6 | 1.561681 | -9.428671E-02 | 2.900219E-02 | -8.979447E-03 | 1.029104E-03 | 0 | 0 |
| 7 | -0.6455515 | -2.599203E-02 | 1.157674E-03 | -3.039551E-04 | -6.128456E-04 | 0 | 0 |
| 8 | -10.08752 | -2.490729E-02 | -2.651769E-05 | 3.595911E-04 | -4.705564E-04 | 0 | 0 |
| 9 | -12.65114 | -2.97957E-02 | 1.626347E-03 | 5.929791E-04 | -1.404506E-05 | 0 | 0 |
| 10 | -1.071704 | -5.029708E-03 | -1.656088E-04 | -3.525839E-04 | 1.886284E-04 | 0 | 0 |
| 11 | -1.802359 | -3.219111E-02 | 1.885319E-03 | 1.425334E-04 | -1.613797E-04 | 3.597321E-05 | -3.203031E-06 |
| 12 | -2.574175 | -2.248485E-02 | 6.073019E-04 | -3.453233E-05 | -6.029119E-06 | 5.934568E-07 | -1.151533E-07 |
| 13 | -11.60409 | -4.553388E-02 | 3.49582E-03 | -3.180846E-05 | -2.611113E-05 | 4.841602E-06 | -2.688688E-07 |
| 14 | -5.450052 | -2.712084E-02 | 1.106529E-03 | 4.771164E-05 | -1.019275E-06 | -1.085111E-07 | -9.4293E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.563 | mm | 0.0183 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.549 | mm | 0.0524 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.536 | mm | 0.0763 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.256 | mm | 0.082 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.438 | mm | 0.0435 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.936 | mm | 0.127 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.815 | mm | 0.0705 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -9.61328): printed focal lengths are computed at the
  555 nm reference wavelength; the table's low-Abbe index is a d-line value.
