# Camera lens, 4 elements, 11.82 mm, f/3.1

- lens: US10139594B2/embodiment-8
- source: US10139594B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.82
- f_number: 3.1
- half_field_deg: 12.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 11.82 mm at f/3.1, with a half field of 12.5 degrees.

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
- Half field: 12.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.516 | air | stop |
| 2 | 2.966 | 1.657 | 1.544 / 55.9 | element 1, asphere |
| 3 | -13.527 | 0.07 | air | asphere |
| 4 | -7.284 | 2.041 | 1.607 / 26.6 | element 2, asphere |
| 5 | 12.515 | 0.546 | air | asphere |
| 6 | -11.154 | 0.582 | 1.65 / 21.5 | element 3, asphere |
| 7 | -6.915 | 0.092 | air | asphere |
| 8 | -3.947 | 0.43 | 1.544 / 55.9 | element 4, asphere |
| 9 | -17.119 | 0.701 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 4.635 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.045909 | -5.254E-03 | 2.2548E-03 | -3.0153E-03 | 1.4936E-03 | -4.676E-04 | 6.9137E-05 | -4.2447E-06 |
| 3 | 18.465 | -3.208E-02 | 5.9174E-02 | -4.8433E-02 | 1.8234E-02 | -3.3423E-03 | 2.4235E-04 | 0 |
| 4 | 5.3121 | -1.2353E-02 | 5.567E-02 | -4.5805E-02 | 1.7713E-02 | -3.3269E-03 | 2.5157E-04 | 0 |
| 5 | 78.918 | 1.3319E-02 | 1.659E-02 | -1.8974E-02 | 1.2876E-02 | -3.2128E-03 | 0 | 0 |
| 6 | 45.63 | -2.4918E-02 | 6.571E-03 | -7.2176E-03 | -4.0606E-03 | 8.2959E-03 | -3.2118E-03 | 0 |
| 7 | 4.5453 | -4.4562E-03 | -1.8978E-02 | -5.0662E-03 | 1.7525E-02 | -8.3175E-03 | 1.1444E-03 | 0 |
| 8 | 1.4327 | 3.1751E-02 | -5.559E-02 | 4.033E-02 | -1.1778E-02 | 1.754E-03 | -1.3682E-04 | 4.7803E-06 |
| 9 | 31.698 | 5.3115E-03 | -1.8032E-02 | 1.844E-02 | -1.0918E-02 | 3.5372E-03 | -5.3443E-04 | 2.9669E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.82 | mm | 0.0473 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.64 | mm | 0.0371 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.3 | mm | 0.0584 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 26.54 | mm | 0.212 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.54 | mm | 0.0763 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
