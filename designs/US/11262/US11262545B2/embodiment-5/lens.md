# Telephoto lens, 6 elements, 14.46 mm, f/3.46

- lens: US11262545B2/embodiment-5
- source: US11262545B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.46
- f_number: 3.46
- half_field_deg: 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 14.46 mm at f/3.46, with a half field of 9.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.82 | air |  |
| 2 | 3.194 | 2.003 | 1.545 / 56.1 | element 1, asphere |
| 3 | 32.573 | 0.151 | air | asphere |
| 4 | 9.678 | 0.359 | 1.614 / 26 | element 2, asphere |
| 5 | 2.632 | 0.113 | air | asphere |
| 6 | 4.457 | 0.96 | 1.488 / 70.4 | element 3 |
| 7 | -20.886 | 0.353 | air |  |
| 8 | infinity | 0.213 | air | stop |
| 9 | -28.341 | 0.521 | 1.544 / 56 | element 4, asphere |
| 10 | 4.538 | 0.732 | air | asphere |
| 11 | -8.132 | 0.452 | 1.669 / 19.5 | element 5, asphere |
| 12 | -4.492 | 0.345 | air | asphere |
| 13 | -7.701 | 0.3 | 1.544 / 56 | element 6, asphere |
| 14 | -23.818 | 0.64 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 5.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.54787 | -9.9427E-04 | -3.806E-04 | 5.7651E-05 | -1.44E-05 | 8.9748E-07 | 0 | 0 |
| 3 | 10 | 1.1258E-02 | -3.016E-03 | 1.6867E-03 | -5.3336E-04 | 8.3214E-05 | 0 | 0 |
| 4 | 24.876 | -3.9521E-02 | 1.9312E-02 | -7.8124E-03 | 1.7167E-03 | -1.8886E-04 | 0 | 0 |
| 5 | 1.0802 | -6.2335E-02 | 2.7291E-02 | -1.3208E-02 | 3.4641E-03 | -5.4031E-04 | 0 | 0 |
| 9 | -1 | -4.3195E-03 | 1.0287E-02 | -8.7703E-04 | -1.2831E-03 | 2.3728E-04 | 0 | 0 |
| 10 | 8.1452 | -5.9677E-03 | -1.5061E-03 | 4.7083E-03 | -2.5235E-03 | -1.3053E-04 | 0 | 0 |
| 11 | 24.568 | 2.8973E-02 | -5.7534E-02 | 4.3754E-02 | -1.9271E-02 | 3.9923E-03 | -1.5165E-04 | 0 |
| 12 | -1 | 4.1168E-02 | -7.895E-02 | 6.0197E-02 | -2.5381E-02 | 4.5783E-03 | -1.3696E-04 | 0 |
| 13 | 13.462 | -1.1998E-02 | -7.4282E-02 | 6.9102E-02 | -3.0083E-02 | 4.9153E-03 | -3.6555E-04 | 6.9239E-05 |
| 14 | -21.853 | -4.4266E-02 | -1.7973E-02 | 1.7757E-02 | -4.2558E-03 | -2.1862E-03 | 1.1773E-03 | -1.5742E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.46 | mm | 0.0578 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.35 | mm | 0.0508 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.63 | mm | 0.061 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.29 | mm | 0.114 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -21.06 | mm | 0.168 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
