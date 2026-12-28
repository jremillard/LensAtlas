# Miniature camera lens, 5 elements, 3.42 mm, f/2.25

- lens: US8917458B2/embodiment-2
- source: US8917458B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.42
- f_number: 2.25
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.42 mm at f/2.25, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.128 | air | stop |
| 2 | 1.89005 | 0.541 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.7167 | 0.254 | air | asphere |
| 4 | -87.2794 | 0.252 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.78503 | 0.258 | air | asphere |
| 6 | 3.6648 | 0.26 | 1.64 / 23.3 | element 3, asphere |
| 7 | 2.50925 | 0.106 | air | asphere |
| 8 | 3.2823 | 1.342 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.8781 | 0.248 | air | asphere |
| 10 | -5.4662 | 0.266 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.8722 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.1436 | 1.73069E-01 | -2.24331E-01 | 2.1762E-01 | -2.03439E-01 | 3.40733E-02 | -2.44759E-02 |
| 3 | -20 | -3.9618E-02 | -7.53668E-02 | -3.00099E-02 | 5.31381E-02 | -8.40712E-02 | 1.78455E-03 |
| 4 | -20 | -8.89532E-02 | -1.26097E-01 | 2.9761E-01 | -6.76351E-01 | 8.26478E-01 | -3.8975E-01 |
| 5 | -5.31024 | -5.45072E-02 | -6.51947E-02 | 1.74491E-01 | -4.24951E-01 | 3.86413E-01 | -1.45054E-01 |
| 6 | 2.31008 | -1.78549E-01 | -8.76471E-02 | 3.11309E-01 | -3.94192E-01 | 1.64844E-01 | -1.12642E-02 |
| 7 | -11.061 | -1.53676E-01 | -6.67232E-02 | 1.27714E-01 | -6.72194E-02 | 4.55893E-02 | -8.6885E-03 |
| 8 | -4.41832 | -7.32151E-02 | 4.71782E-02 | -2.09386E-01 | 3.05719E-01 | -1.71624E-01 | 3.35208E-02 |
| 9 | -4.70049 | -7.96726E-02 | 1.26542E-01 | -1.27743E-01 | 6.62485E-02 | -1.69256E-02 | 1.34786E-03 |
| 10 | 2.99993 | -5.21975E-02 | -4.71388E-02 | 3.47568E-02 | -7.64285E-03 | -1.68544E-03 | 7.6768E-04 |
| 11 | -6.0693 | -9.26162E-02 | 3.47504E-02 | -1.08258E-02 | 1.93406E-03 | -2.31866E-04 | 2.42015E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.42 | mm | 0.0137 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -13.64 | mm | 0.109 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.46 | mm | 0.0117 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.39 | mm | 0.0111 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
