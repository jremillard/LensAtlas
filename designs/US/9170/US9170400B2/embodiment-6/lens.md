# Miniature camera lens, 6 elements, 4.8 mm, f/2.4

- lens: US9170400B2/embodiment-6
- source: US9170400B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.8
- f_number: 2.4
- half_field_deg: 38.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.8 mm at f/2.4, with a half field of 38.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.674 | 0.591 | 1.535 / 55.7 | element 1, asphere |
| 2 | 14.02 | 0.08 | air | asphere |
| 3 | infinity | 0.329 | air | stop |
| 4 | 4.375 | 0.328 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.411 | 0.372 | air | asphere |
| 6 | 10.687 | 0.788 | 1.544 / 55.9 | element 3, asphere |
| 7 | -6.229 | 0.372 | air | asphere |
| 8 | -4.569 | 0.32 | 1.634 / 23.8 | element 4, asphere |
| 9 | -9.573 | 0.256 | air | asphere |
| 10 | -33.901 | 0.944 | 1.535 / 55.7 | element 5, asphere |
| 11 | -1.178 | 0.265 | air | asphere |
| 12 | 15.372 | 0.45 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.022 | 0.85 | air | asphere |
| 14 | infinity | 0.37 | 1.517 / 64.2 |  |
| 15 | infinity | 0.389 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.2784 | -2.5777E-03 | 8.6083E-04 | 3.2637E-05 | 1.6925E-04 | -4.916E-05 | 5.6877E-05 |
| 2 | -1 | -5.8364E-04 | 5.0355E-03 | 3.8807E-04 | -1.0539E-03 | -2.8395E-04 | 5.5212E-04 |
| 4 | -17.065 | -4.7516E-02 | 9.1374E-03 | -4.7377E-03 | 1.6105E-04 | -4.2104E-04 | 2.9261E-05 |
| 5 | -6.4485 | -1.4126E-02 | 3.0979E-03 | 7.2777E-04 | -1.2471E-03 | 1.3519E-04 | 4.6026E-05 |
| 6 | 0.64885 | -1.0317E-02 | -2.7564E-04 | -2.7455E-04 | -4.827E-04 | 4.2549E-05 | 2.0739E-05 |
| 7 | -0.032553 | -1.8045E-02 | -1.6399E-03 | -1.7291E-03 | 4.0073E-04 | -5.3762E-05 | 0 |
| 8 | 3.4416 | -1.1775E-02 | 2.0135E-03 | 4.0579E-04 | 6.3492E-04 | -6.0716E-05 | -1.1102E-05 |
| 9 | 10.458 | -2.2692E-02 | 2.4939E-03 | 3.3609E-04 | 6.5754E-05 | 8.2448E-06 | 0 |
| 10 | -20 | -1.2217E-02 | 9.4706E-04 | -2.6752E-04 | -9.6236E-05 | 2.0539E-05 | -3.6476E-06 |
| 11 | -4.5285 | -2.0245E-02 | 7.3349E-03 | -1.3811E-03 | 2.0155E-04 | -1.5946E-06 | -2.2397E-06 |
| 12 | -1 | -3.7173E-02 | 7.6159E-04 | 6.7092E-04 | -3.7364E-05 | -3.6085E-06 | 2.6455E-07 |
| 13 | -4.9486 | -2.3565E-02 | 3.3508E-03 | -3.4363E-04 | 1.5671E-05 | -3.5459E-07 | 8.3415E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.07 | mm | 0.0486 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.06 | mm | 0.0725 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.35 | mm | 0.0588 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.14 | mm | 0.113 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
