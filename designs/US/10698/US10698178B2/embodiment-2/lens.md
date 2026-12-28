# Telephoto lens, 6 elements, 14.01 mm, f/3.17

- lens: US10698178B2/embodiment-2
- source: US10698178B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: telephoto lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.01
- f_number: 3.17
- half_field_deg: 9.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 14.01 mm at f/3.17, with a half field of 9.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 9.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.553 | 0.5 | 1.534 / 55.9 | element 1, asphere |
| 2 | -6.773 | 0.03 | air | asphere |
| 3 | infinity | -0.01 | air |  |
| 4 | 2.868 | 2.077 | 1.534 / 55.9 | element 2, asphere |
| 5 | 12.869 | 0.24 | air | asphere |
| 6 | 11.999 | 0.25 | 1.688 / 18.7 | element 3, asphere |
| 7 | 3.388 | 0.475 | air | asphere |
| 8 | 35.559 | 0.407 | 1.642 / 22.5 | element 4, asphere |
| 9 | -27.586 | -0.069 | air | asphere |
| 10 | infinity | 0.892 | air | stop |
| 11 | -13.739 | 1.205 | 1.688 / 18.7 | element 5, asphere |
| 12 | -6.763 | 0.524 | air | asphere |
| 13 | -5.264 | 0.3 | 1.544 / 56 | element 6, asphere |
| 14 | 43.491 | 0.64 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 5.038 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.0368 | 4.1762E-03 | -1.9336E-03 | 3.0233E-04 | -2.2856E-05 | 6.799E-07 | 0 | 0 |
| 2 | 3.2777 | 1.9853E-03 | -7.4822E-04 | -1.3495E-05 | 1.3122E-05 | -1.0958E-06 | 0 | 0 |
| 4 | 0.32124 | -3.7058E-03 | 9.1399E-04 | -8.0919E-05 | -8.6395E-06 | 1.6596E-06 | 0 | 0 |
| 5 | -9.6788 | 7.1581E-03 | -6.1212E-03 | 5.0335E-03 | -1.4694E-03 | 2.1858E-04 | 0 | 0 |
| 6 | -26.053 | -1.8415E-02 | 1.3186E-02 | -8.7828E-03 | 2.6964E-03 | -3.6691E-04 | 1.626E-05 | 0 |
| 7 | 2.489 | -4.3033E-02 | 2.7295E-02 | -1.0806E-02 | 2.5548E-03 | -3.9365E-04 | 0 | 0 |
| 8 | 90 | 1.0059E-02 | -4.9791E-02 | 4.6678E-02 | -2.1155E-02 | 5.0425E-03 | -5.3827E-04 | 0 |
| 9 | 0 | 4.1299E-02 | -8.4824E-02 | 5.4835E-02 | -2.1076E-02 | 4.5902E-03 | -4.5523E-04 | 0 |
| 11 | 25.442 | 4.8591E-02 | -6.4021E-02 | 3.9066E-02 | -2.0664E-02 | 9.7452E-03 | -2.8942E-03 | 3.6741E-04 |
| 12 | -11.27 | 3.4657E-02 | -5.1109E-02 | 2.8446E-02 | -8.8455E-03 | 2.2251E-03 | -6.1678E-04 | 9.2782E-05 |
| 13 | -4.3612 | -2.0648E-02 | -5.873E-02 | 6.3775E-02 | -3.0633E-02 | 8.1045E-03 | -1.4118E-03 | 1.474E-04 |
| 14 | -48.341 | -3.5019E-02 | -1.4882E-02 | 3.1407E-02 | -1.8284E-02 | 5.1145E-03 | -6.8587E-04 | 3.3317E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.01 | mm | 0.056 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 100.43 | mm | 0.803 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.27 | mm | 0.194 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.08 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.61 | mm | 0.0689 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
