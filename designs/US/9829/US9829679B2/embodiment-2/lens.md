# Miniature camera lens, 6 elements, 5.908 mm, f/1.7

- lens: US9829679B2/embodiment-2
- source: US9829679B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.908
- f_number: 1.7
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 5.908 mm at
f/1.7, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 9.143553232 | 1.3 | 1.544 / 55.96 | element 1, asphere |
| 3 | -14.21076953 | 0 | air | asphere |
| 4 | infinity | 0.139 | air |  |
| 5 | 3.883506563 | 0.35 | 1.642 / 22.46 | element 2, asphere |
| 6 | 2.542254587 | 0.353 | air | asphere |
| 7 | 5.159333964 | 1.353 | 1.544 / 55.96 | element 3, asphere |
| 8 | -83.45532538 | 0.635 | air | asphere |
| 9 | -2.462872853 | 1.134 | 1.544 / 55.96 | element 4, asphere |
| 10 | -3.033307768 | 0.05 | air | asphere |
| 11 | 3.577324374 | 0.475 | 1.584 / 29.88 | element 5, asphere |
| 12 | -3.598676562 | 0.221 | air | asphere |
| 13 | -11.83009685 | 0.888 | 1.642 / 22.46 | element 6, asphere |
| 14 | 2.240756706 | 0.822 | air | asphere |
| 15 | infinity | 0 | 1.517 / 64.13 |  |
| 16 | infinity | 1.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 15.52658 | -8.681658E-03 | 1.845993E-03 | -3.879186E-03 | 2.514534E-03 | -9.737351E-04 | 1.992789E-04 | -1.728027E-05 |
| 3 | -37.52184 | -2.322803E-02 | 5.292353E-03 | -3.181164E-03 | 1.039589E-03 | -1.71439E-04 | 9.461547E-06 | 1.469456E-07 |
| 5 | 1.5279 | -5.555401E-02 | 1.721085E-02 | -1.088565E-02 | 4.5646E-03 | -1.167692E-03 | 1.635703E-04 | -1.00317E-05 |
| 6 | -0.07410723 | -5.570676E-02 | 1.669248E-02 | -8.449983E-03 | 2.80524E-03 | -5.944786E-04 | 7.06547E-05 | -3.55015E-06 |
| 7 | -30.11631 | 1.18701E-02 | -9.782588E-03 | 4.653639E-03 | -1.872456E-03 | 4.062466E-04 | -4.122732E-05 | 1.574765E-06 |
| 8 | 12.5609 | 3.225975E-03 | -2.993131E-03 | 1.278821E-03 | -2.891801E-04 | 2.589864E-05 | -1.450377E-06 | 8.2134E-08 |
| 9 | -1.668609 | 2.996025E-02 | -1.098785E-02 | 3.071191E-03 | -2.038341E-04 | -6.05317E-05 | 1.056778E-05 | -4.639078E-07 |
| 10 | -7.348841 | -8.888258E-02 | 4.0899E-02 | -1.24513E-02 | 2.447856E-03 | -2.857855E-04 | 1.78284E-05 | -4.42035E-07 |
| 11 | 0.0907238 | -2.278858E-02 | 1.306249E-02 | -5.96051E-03 | 1.295678E-03 | -1.605984E-04 | 1.056885E-05 | -2.818643E-07 |
| 12 | -0.4061189 | 1.621268E-01 | -5.933169E-02 | 1.308211E-02 | -1.836109E-03 | 1.564065E-04 | -7.376597E-06 | 1.483678E-07 |
| 13 | -3.865251 | 8.553415E-02 | -3.784335E-02 | 9.288865E-03 | -1.340037E-03 | 1.123122E-04 | -5.087019E-06 | 9.627554E-08 |
| 14 | -3.12362 | -1.35254E-02 | 1.472329E-03 | -9.720593E-05 | 3.150477E-06 | -1.463134E-08 | -2.91772E-09 | 7.864E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.908 | mm | 0.0236 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.399 | mm | 0.0832 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.665 | mm | 0.101 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.951 | mm | 0.0716 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -80.463 | mm | 0.644 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.131 | mm | 0.025 | printed | TABLE-US-00004 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.838 | mm | 0.0227 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful values** `f_element2` (calculated -12.7684), `f_element6` (calculated -2.86379):
  printed focal length is at the 555 nm reference wavelength, the indices are d-line values.
