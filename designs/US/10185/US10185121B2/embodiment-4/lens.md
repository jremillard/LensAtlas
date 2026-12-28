# Miniature camera lens, 4 elements, 1.058 mm, f/2

- lens: US10185121B2/embodiment-4
- source: US10185121B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.058
- f_number: 2
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.058 mm at
f/2, with a half field of 44 degrees.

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
- Half field: 44.0006 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.023 | air | stop |
| 2 | 0.840765342 | 0.238 | 1.544 / 56.09 | element 1, asphere |
| 3 | -7.312105469 | 0.108 | air | asphere |
| 4 | -8.745659121 | 0.103 | 1.642 / 22.46 | element 2, asphere |
| 5 | 5.132048387 | 0.086 | air | asphere |
| 6 | -0.420830664 | 0.216 | 1.544 / 56.09 | element 3, asphere |
| 7 | -0.31192765 | 0.011 | air | asphere |
| 8 | 0.613893843 | 0.238 | 1.544 / 56.09 | element 4, asphere |
| 9 | 0.387219625 | 0.133 | air | asphere |
| 10 | infinity | 0.09 | 1.517 / 64.13 |  |
| 11 | infinity | 0.357 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -21.41502 | 4.382662E+00 | -1.135749E+02 | 2.681053E+03 | -4.84454E+04 | 4.802204E+05 | -2.058779E+06 | 0 |
| 3 | -0.000002688973 | -3.721394E+00 | -1.078201E+01 | -1.773198E+02 | 3.110586E+03 | -1.912642E+04 | -2.481075E+03 | 0 |
| 4 | -0.03678229 | -9.134681E+00 | 1.176467E+02 | -5.282429E+03 | 7.705473E+04 | -4.593269E+05 | 9.719542E+05 | 0 |
| 5 | -90 | -1.927431E+00 | 3.00706E+01 | -6.864788E+02 | 3.878909E+03 | -6.088404E+02 | -3.376491E+04 | 0 |
| 6 | -0.09322651 | 1.005624E+01 | -7.551706E+01 | 2.477008E+03 | -4.103152E+04 | 3.307119E+05 | -1.285007E+06 | 1.969606E+06 |
| 7 | -3.541675 | -6.176924E+00 | 2.767743E+01 | 5.797746E+02 | -1.919075E+04 | 3.010528E+05 | -2.645229E+06 | 1.348202E+07 |
| 8 | -0.1296261 | -2.954707E+00 | -3.078835E+01 | 4.575379E+02 | -3.303547E+03 | 1.386004E+04 | -3.34063E+04 | 3.968931E+04 |
| 9 | -3.74741 | -2.765039E+00 | 1.542952E+01 | -9.712726E+01 | 5.172727E+02 | -2.022424E+03 | 5.253527E+03 | -8.407185E+03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -3.707071E+07 | 4.215308E+07 |
| 8 | -8.536754E+03 | -1.688076E+04 |
| 9 | 7.434929E+03 | -2.770327E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0576 | mm | 0.006 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.396 | mm | 0.0112 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.979 | mm | 0.0398 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.298 | mm | 0.0104 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.056 | mm | 0.0244 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -5.0231): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
