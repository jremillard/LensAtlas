# Miniature camera lens, 6 elements, 4.71 mm, f/1.8

- lens: US10520705B2/embodiment-11
- source: US10520705B2
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.71
- f_number: 1.8
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.71 mm at f/1.8, with a half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.478 | air | stop |
| 2 | 1.839 | 1.004 | 1.545 / 56.1 | element 1, asphere |
| 3 | -35.472 | 0.027 | air | asphere |
| 4 | -41.646 | 0.271 | 1.639 / 23.5 | element 2, asphere |
| 5 | 4.486 | 0.246 | air | asphere |
| 6 | infinity | 0.156 | air |  |
| 7 | 14.636 | 0.302 | 1.614 / 26 | element 3, asphere |
| 8 | 7.439 | 0.141 | air | asphere |
| 9 | 53.229 | 0.29 | 1.614 / 26 | element 4, asphere |
| 10 | -142.888 | 0.456 | air | asphere |
| 11 | 3.945 | 0.791 | 1.544 / 56 | element 5, asphere |
| 12 | -31.488 | 0.542 | air | asphere |
| 13 | 10.195 | 0.422 | 1.534 / 55.9 | element 6, asphere |
| 14 | 1.748 | 0.4 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.345 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5672 | 4.0548E-03 | 1.0975E-02 | -1.3102E-02 | 5.9578E-03 | -1.4884E-03 | -4.3933E-04 | 0 |
| 3 | 0 | -6.4204E-02 | 1.4896E-01 | -1.6346E-01 | 7.8695E-02 | -1.5164E-02 | 0 | 0 |
| 4 | -35.249 | -5.2934E-02 | 2.1698E-01 | -2.4459E-01 | 1.4154E-01 | -3.2958E-02 | 1.5209E-03 | 0 |
| 5 | 1.5839 | -1.4876E-03 | 1.0175E-01 | -1.3289E-01 | 1.3448E-01 | -7.983E-02 | 2.6795E-02 | 0 |
| 7 | 89.755 | -1.3209E-01 | 1.5192E-01 | -3.5811E-01 | 4.2367E-01 | -2.8656E-01 | 8.213E-02 | 0 |
| 8 | 7.0665 | -1.6191E-01 | 1.3457E-01 | -1.4354E-01 | 7.2746E-02 | -3.059E-02 | 9.1602E-03 | 0 |
| 9 | -84.326 | -1.8305E-01 | 7.7896E-02 | 1.1546E-01 | -1.85E-01 | 9.8628E-02 | -1.9535E-02 | 0 |
| 10 | -0.52622 | -1.6717E-01 | 9.3023E-02 | -1.9846E-02 | 1.9769E-02 | -1.7275E-02 | 5.5711E-03 | -6.1707E-04 |
| 11 | -0.56505 | -5.2754E-02 | -3.6336E-03 | 1.6055E-02 | -1.2165E-02 | 4.2961E-03 | -8.0033E-04 | 7.9762E-05 |
| 12 | -67.292 | 1.4432E-02 | -2.9206E-02 | 2.5081E-02 | -1.2267E-02 | 3.5599E-03 | -6.3406E-04 | 6.7865E-05 |
| 13 | -38.19 | -2.1536E-01 | 9.2696E-02 | -2.0495E-02 | 3.1264E-03 | -4.5503E-04 | 6.387E-05 | -6.3355E-06 |
| 14 | -7.4351 | -1.0535E-01 | 4.1714E-02 | -1.0883E-02 | 1.8367E-03 | -2.0166E-04 | 1.4476E-05 | -6.8751E-07 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | -3.8281E-06 | 5.946E-08 |
| 12 | -3.9931E-06 | 9.9164E-08 |
| 13 | 3.4978E-07 | -7.9934E-09 |
| 14 | 2.1496E-08 | -3.5802E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.71 | mm | 0.0188 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.33 | mm | 0.0506 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -25.05 | mm | 0.2 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 63.22 | mm | 0.506 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.5 | mm | 0.052 | printed | TABLE-US-00030 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.02 | mm | 0.0322 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
